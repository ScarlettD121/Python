#Scarlett Dowdle
#November 18, 2026
#DESCRIPTION: Check a URL ageinst lists in files, approve deny, and review. log each file checked
import datetime


def main():
    url = input("Enter a URL to access: ")
    print()
    lists = get_lists()
    approve_list = lists[0]
    deny_list = lists[1]

    check_url(url, approve_list, deny_list)

def check_url(url, approve_list, deny_list):
    if url in approve_list:
        approve(url)
    elif url in deny_list:
        deny(url)
    else:
        review(url)


def get_lists():
    with open('approve.txt', 'r') as file:
        approve_list = file.read().splitlines()
    with open('deny.txt', 'r') as file:
        deny_list = file.read().splitlines()
    return (approve_list, deny_list)

def approve(url):
    print("ACCESS GRANTED")
    print("-"*50)
    print(f"       CONTENT FROM: {url}")
    print("-"*50)
    print("This website has been verified as safe by your organization.\nFeel free to browse this content for business or educational purposes.\nRemember to follow the organization's acceptable use policy.")
    print("-"*50)
    print()
    log(url, "APPROVE")

def deny(url):
    print("ACCESS DENIED")
    print("-"*50)
    print(f"       BLOCKED URL: {url}")
    print("-"*50)
    print("This website has been blocked by your organization's web filter.\nReason: This URL is on the deny list.\nIf you believe this is an error, please contact IT support.")
    print("-"*50)
    print()
    log(url, "DENY")

def review(url):
    print("URL UNDER REVIEW")
    print("-"*50)
    print(f"       PENDING REVIEW: {url}")
    print("-"*50)
    print("This website is not on the approve or deny lists.\nIt has been submitted for review by the security team.\nAccess is currently restricted until review is complete.\nPlease check back later or contact IT if urgent access is needed.")
    print("-"*50)
    print()
    with open('review.txt','a') as f:
        f.write(url + "\n")
    print("URL has been added to review.txt for security team review.")
    print()
    log(url, "REVIEW")


def log(url, status):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_text = f"{timestamp} - URL: {url} - STATUS: {status}\n"
    with open('log.txt', 'a') as log:
        log.write(log_text)
    print("This access attempt has been logged to log.txt")



main()

