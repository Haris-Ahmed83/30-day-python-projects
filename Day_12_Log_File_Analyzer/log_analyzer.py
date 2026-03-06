
import re
import argparse
from collections import Counter, defaultdict
import datetime

class LogAnalyzer:
    def __init__(self, log_file_path):
        self.log_file_path = log_file_path
        self.log_entries = []
        self.parse_logs()

    def parse_logs(self):
        # This is a basic parser. It can be extended to handle different log formats.
        # For demonstration, let's assume a simple format: [TIMESTAMP] [LEVEL] MESSAGE
        # Or Apache Common Log Format: IP - - [DD/Mon/YYYY:HH:MM:SS +ZZZZ] "METHOD /PATH HTTP/1.1" STATUS SIZE
        log_pattern_simple = re.compile(r'^\[(.*?)\] \[(.*?)\] (.*)$')
        log_pattern_apache = re.compile(r'^(?P<ip>\S+) \S+ \S+ \[(?P<timestamp>[\w\d:/]+\s[+\-]\d{4})\] "(?P<method>\S+) (?P<path>\S+)\s(?P<protocol>\S+)" (?P<status>\d{3}) (?P<size>\S+)$')

        with open(self.log_file_path, 'r') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue

                match_simple = log_pattern_simple.match(line)
                match_apache = log_pattern_apache.match(line)

                if match_simple:
                    timestamp_str, level, message = match_simple.groups()
                    try:
                        # Attempt to parse timestamp, adjust format as needed
                        timestamp = datetime.datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                    except ValueError:
                        timestamp = None # Or handle error
                    self.log_entries.append({
                        'type': 'simple',
                        'timestamp': timestamp,
                        'level': level.upper(),
                        'message': message,
                        'original_line': line
                    })
                elif match_apache:
                    data = match_apache.groupdict()
                    try:
                        # Example: 06/Mar/2026:12:34:56 +0000
                        timestamp = datetime.datetime.strptime(data['timestamp'], '%d/%b/%Y:%H:%M:%S %z')
                    except ValueError:
                        timestamp = None
                    self.log_entries.append({
                        'type': 'apache',
                        'ip': data['ip'],
                        'timestamp': timestamp,
                        'method': data['method'],
                        'path': data['path'],
                        'protocol': data['protocol'],
                        'status': int(data['status']),
                        'size': int(data['size']) if data['size'].isdigit() else 0,
                        'original_line': line
                    })
                else:
                    self.log_entries.append({
                        'type': 'unparsed',
                        'original_line': line
                    })

    def get_log_level_distribution(self):
        levels = [entry['level'] for entry in self.log_entries if entry['type'] == 'simple' and 'level' in entry]
        return Counter(levels)

    def get_top_messages(self, num=5):
        messages = [entry['message'] for entry in self.log_entries if entry['type'] == 'simple' and 'message' in entry]
        return Counter(messages).most_common(num)

    def get_status_code_distribution(self):
        statuses = [entry['status'] for entry in self.log_entries if entry['type'] == 'apache' and 'status' in entry]
        return Counter(statuses)

    def get_top_ips(self, num=5):
        ips = [entry['ip'] for entry in self.log_entries if entry['type'] == 'apache' and 'ip' in entry]
        return Counter(ips).most_common(num)

    def detect_error_spikes(self, window_minutes=5, error_threshold=5):
        # Simple anomaly detection: count errors within a time window
        error_events = sorted([e for e in self.log_entries if e['type'] == 'simple' and e['level'] == 'ERROR' and e['timestamp']], key=lambda x: x['timestamp'])
        
        anomalies = []
        if not error_events:
            return anomalies

        for i, current_error in enumerate(error_events):
            window_start = current_error['timestamp'] - datetime.timedelta(minutes=window_minutes)
            errors_in_window = 0
            for j in range(i, -1, -1):
                if error_events[j]['timestamp'] >= window_start:
                    errors_in_window += 1
                else:
                    break
            
            if errors_in_window >= error_threshold:
                anomalies.append(f"High error rate detected: {errors_in_window} errors within {window_minutes} minutes around {current_error['timestamp']}")
        
        return list(set(anomalies)) # Return unique anomaly messages

    def analyze(self):
        print(f"\n--- Analysis for {self.log_file_path} ---")
        
        simple_logs_present = any(e['type'] == 'simple' for e in self.log_entries)
        apache_logs_present = any(e['type'] == 'apache' for e in self.log_entries)

        if simple_logs_present:
            print("\nLog Level Distribution (Simple Logs):")
            for level, count in self.get_log_level_distribution().items():
                print(f"  {level}: {count}")

            print("\nTop 5 Most Frequent Messages (Simple Logs):")
            for message, count in self.get_top_messages():
                print(f"  '{message}': {count}")
            
            error_spikes = self.detect_error_spikes()
            if error_spikes:
                print("\nDetected Error Spikes:")
                for anomaly in error_spikes:
                    print(f"  - {anomaly}")
            else:
                print("\nNo significant error spikes detected.")

        if apache_logs_present:
            print("\nHTTP Status Code Distribution (Apache Logs):")
            for status, count in self.get_status_code_distribution().items():
                print(f"  {status}: {count}")
            
            print("\nTop 5 Most Frequent IPs (Apache Logs):")
            for ip, count in self.get_top_ips():
                print(f"  {ip}: {count}")

        unparsed_logs = [e for e in self.log_entries if e['type'] == 'unparsed']
        if unparsed_logs:
            print(f"\n{len(unparsed_logs)} unparsed log lines detected. Consider extending parser.")
            # Optionally print a few examples
            for i, entry in enumerate(unparsed_logs[:3]):
                print(f"  Example {i+1}: {entry['original_line']}")


def main():
    parser = argparse.ArgumentParser(description="Analyze server log files.")
    parser.add_argument('log_file', help="Path to the log file to analyze.")
    args = parser.parse_args()

    analyzer = LogAnalyzer(args.log_file)
    analyzer.analyze()

if __name__ == "__main__":
    main()
