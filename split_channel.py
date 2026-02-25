import os
import csv

class SplitChannel:
    def __init__(self, export_dir, output_folder='channels_logs'):
        self.export_dir = export_dir
        self.output_folder = os.path.join(export_dir, output_folder)

    def split(self):

        input_file = os.path.join(self.export_dir, "digital.csv")

        if not os.path.exists(input_file):
            raise FileNotFoundError(f"digital.csv not found in {self.export_dir}")

        os.makedirs(self.output_folder, exist_ok=True)

        with open(input_file, 'r', newline='') as csvfile:
            reader = csv.reader(csvfile)

            headers = [h.strip() for h in next(reader)]

            # Detect time column
            time_idx = None
            for i, h in enumerate(headers):
                if "Time" in h:
                    time_idx = i
                    break

            if time_idx is None:
                raise ValueError("Time column not found")

            # Detect "Channel X" columns
            channel_indices = []
            channel_names = {}

            for i, header in enumerate(headers):
                if header.startswith("Channel"):
                    number = header.split()[-1]
                    if number.isdigit():
                        channel_indices.append(i)
                        channel_names[i] = f"D{number}"

            if not channel_indices:
                raise ValueError("No Channel columns detected")

            # Sort channels numerically
            channel_indices.sort(key=lambda i: int(channel_names[i][1:]))

            # Open output files
            files = {}
            for idx in channel_indices:
                filename = os.path.join(self.output_folder, f"{channel_names[idx]}.csv")
                f = open(filename, 'w', newline='')
                writer = csv.writer(f)
                writer.writerow(["Time [s]", channel_names[idx]])
                files[idx] = (f, writer)

            # Write rows
            for row in reader:
                time_value = row[time_idx]
                for idx in channel_indices:
                    files[idx][1].writerow([time_value, row[idx]])

            # Close files
            for f, _ in files.values():
                f.close()

        print("Channels successfully split.")