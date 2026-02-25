# saleae_example.py

import os
from saleae import automation
from datetime import datetime


class SaleaeExample:
    """
    Handles:
        - Connecting to Saleae Logic
        - Running timed capture
        - Adding SPI analyzer
        - Exporting analyzer + raw digital data
        - Saving .sal capture file
    """

    def __init__(self, port=10430, device_id='7236551F6AE23819'):
        self.port = port
        self.device_id = device_id

    def run_capture(self):
        print("Connecting to Saleae Logic...")

        with automation.Manager.connect(port=self.port) as manager:

            # Configure device
            device_configuration = automation.LogicDeviceConfiguration(
                enabled_digital_channels=[0,1,2,3,4,5,6,7],
                digital_sample_rate=10_000_000,
                digital_threshold_volts=3.3,
            )

            # Capture for fixed duration
            capture_configuration = automation.CaptureConfiguration(
                capture_mode=automation.TimedCaptureMode(duration_seconds=5.0)
            )

            print("Starting capture...")

            with manager.start_capture(
                device_id=self.device_id,
                device_configuration=device_configuration,
                capture_configuration=capture_configuration
            ) as capture:

                capture.wait()
                print("Capture complete.")

                # Add SPI analyzer
                spi_analyzer = capture.add_analyzer(
                    'SPI',
                    label='SPI Analyzer',
                    settings={
                        'MISO': 0,
                        'Clock': 1,
                        'Enable': 2,
                        'Bits per Transfer': '8 Bits per Transfer (Standard)'
                    }
                )

                # Create timestamped output directory
                output_dir = os.path.join(
                    os.getcwd(),
                    f'output-{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}'
                )
                os.makedirs(output_dir, exist_ok=True)

                print(f"Exporting data to: {output_dir}")

                # Export SPI analyzer table
                capture.export_data_table(
                    filepath=os.path.join(output_dir, 'spi_export.csv'),
                    analyzers=[spi_analyzer]
                )

                # Export raw digital data (creates digital.csv)
                capture.export_raw_data_csv(
                    directory=output_dir,
                    digital_channels=[0,1,2,3,4,5,6,7]
                )

                # Save capture file
                capture.save_capture(
                    filepath=os.path.join(output_dir, 'example_capture.sal')
                )

        print("Export complete.")
        return output_dir