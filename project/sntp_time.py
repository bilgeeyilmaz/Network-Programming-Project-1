import ntplib
from time import ctime, time

def get_sntp_time():
    """
    This function gets the current time from an NTP server
    and compares it with the local system time.
    It shows the time difference in seconds.
    
    """
    try:
        client = ntplib.NTPClient()
        response = client.request('pool.ntp.org')
        server_time = response.tx_time
        local_time = time()
        difference = server_time - local_time

        print("SNTP Time Synchronization")
        print(f"NTP Server : pool.ntp.org")
        print(f"Server Time: {ctime(server_time)}")
        print(f"Local Time : {ctime(local_time)}")
        print(f"Difference : {difference:.3f} seconds")
    except Exception as e:
        print("Error while retrieving time:", e)

if __name__ == "__main__":
    get_sntp_time()
