# main.py

import sys
import traceback
from saleae_example import SaleaeExample
from split_channel import SplitChannel


def main():
    print("===================================")
    print("   Saleae Capture & Channel Split  ")
    print("===================================\n")

    try:
        # ---------------------------------
        # Step 1: Run Capture & Export
        # ---------------------------------
        print("Step 1: Capturing data from Saleae...\n")

        capture = SaleaeExample()
        export_dir = capture.run_capture()

        if not export_dir:
            raise RuntimeError("Capture did not return a valid export directory.")

        print(f"\n✔ Data captured and exported to:\n  {export_dir}")

        # ---------------------------------
        # Step 2: Split Channels
        # ---------------------------------
        print("\nStep 2: Splitting digital channels...\n")

        splitter = SplitChannel(export_dir, output_folder="channels_logs")
        splitter.split()

        print("\n✔ Channel log splitting complete.")
        print(f"  Files saved in: {export_dir}/channels_logs")

        print("\n==== PROCESS COMPLETED SUCCESSFULLY ====\n")

    except Exception as e:
        print("\n❌ ERROR OCCURRED")
        print("-----------------------------------")
        print(str(e))
        print("\nDetailed Traceback:")
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()