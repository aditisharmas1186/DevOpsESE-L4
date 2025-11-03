import requests
import threading
import time
import sys

def send_requests(url, count, results):
    """Send multiple requests to create load"""
    for i in range(count):
        try:
            start_time = time.time()
            response = requests.get(url, timeout=10)
            end_time = time.time()
            
            if response.status_code == 200:
                results['success'] += 1
                results['response_times'].append(end_time - start_time)
            else:
                results['failed'] += 1
                
            print(f"Request {i+1}: Status {response.status_code}, Time: {end_time - start_time:.2f}s")
            
        except Exception as e:
            print(f"Request failed: {e}")
            results['failed'] += 1

def main():
    if len(sys.argv) < 2:
        print("Usage: python load-test.py <service-url>")
        print("Example: python load-test.py http://localhost:80")
        return
    
    base_url = sys.argv[1]
    heavy_work_url = f"{base_url}/heavy-work"
    
    print(f"🚀 Starting load test on: {heavy_work_url}")
    print("📈 This will create CPU load to trigger autoscaling...")
    print("⏰ Load test will run for 5 minutes")
    print("Press Ctrl+C to stop early\n")
    
    # Track results
    results = {
        'success': 0,
        'failed': 0,
        'response_times': []
    }
    
    # Create multiple threads to simulate concurrent users
    threads = []
    num_threads = 20  # Number of concurrent users
    requests_per_thread = 50  # Requests per user
    
    start_time = time.time()
    
    for i in range(num_threads):
        thread = threading.Thread(target=send_requests, args=(heavy_work_url, requests_per_thread, results))
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    total_time = time.time() - start_time
    
    # Print summary
    print("\n" + "="*50)
    print("LOAD TEST SUMMARY")
    print("="*50)
    print(f"Total Requests: {results['success'] + results['failed']}")
    print(f"Successful: {results['success']}")
    print(f"Failed: {results['failed']}")
    print(f"Total Time: {total_time:.2f} seconds")
    
    if results['response_times']:
        avg_response_time = sum(results['response_times']) / len(results['response_times'])
        print(f"Average Response Time: {avg_response_time:.2f} seconds")
        print(f"Requests per Second: {results['success'] / total_time:.2f}")
    
    print("\nNow check your Kubernetes pods with: kubectl get pods -w")
    print("You should see more pods being created!")

if __name__ == "__main__":
    main()