from markdownify import markdownify as md
from datetime import datetime
from bs4 import BeautifulSoup
import subprocess
import argparse
import requests
import logging
import json


# Define globals
parser = argparse.ArgumentParser(
    prog='AdventOfCode Puller',
    description='Grabs a specified day for advent of code and creates the directories.')
parser.add_argument('day', type=int, help='What day to pull')
parser.add_argument('-y', '--year', type=int, default=datetime.now().year, help=f'What year? (default: {datetime.now().year})')

logger = logging.getLogger(__name__)


# Functions
def log(message, kind="info"):
    styles = {
        "info":    ("\033[36m", "[*]", logger.info),
        "success": ("\033[32m", "[+]", logger.info),
        "error":   ("\033[31m", "[-]", logger.error),
    }
    color, prefix, write = styles.get(kind, styles["info"])
    write(f"{color}{prefix}\033[0m {message}")


def aocRequest(path, baseurl="https://adventofcode.com", cookieFile="cookies.json", timeout=10):
    url = baseurl + '/' + path.lstrip('/')

    cookies = {}
    if cookieFile:
        with open(cookieFile, encoding="utf-8") as file:
            cookies = json.load(file)

    try:
        response = requests.get(
            url,
            cookies=cookies,
            timeout=timeout,
            headers={"User-Agent": "Samsung Galaxy Fridge/1.0"},
        )
        response.raise_for_status()
        return response

    except requests.exceptions.Timeout:
        log("The request timed out.", "error")
    except requests.exceptions.ConnectionError:
        log("Could not connect to the website.", "error")
    except requests.exceptions.HTTPError as e:
        log(f"The website returned an HTTP error: {e}", "error")
    except requests.exceptions.RequestException as e:
        log(f"Request failed: {e}", "error")

    return None


def main(args):

    print(f"""
 █████╗  ██████╗  ██████╗
██╔══██╗██╔═══██╗██╔════╝
███████║██║   ██║██║     
██╔══██║██║   ██║██║     
██║  ██║╚██████╔╝╚██████╗
╚═╝  ╚═╝ ╚═════╝  ╚═════╝""")
    print(f"~ {args.year}.{args.day:02d} ~")


    # Validate day
    r = aocRequest(f"/{args.year}")
    soup = BeautifulSoup(r.text, "html.parser")
    anchor = soup.find("a", {"class": f"calendar-day{args.day}"})
    if(anchor is None):
        log("That day doesn't exist!", "error")
        exit()


    # Get the Challenge
    r = aocRequest(anchor.get("href"))
    soup = BeautifulSoup(r.text, "html.parser")
    articles = soup.find_all("article", {"class": "day-desc"})
    markdown = md(''.join(str(articles)))
    answers = soup.find("main").find_all("p", recursive=False)[:len(articles)]


    # Ensure directories exist
    challengeDir = f"{args.year}/day{args.day:02d}"
    subprocess.run(["mkdir","-p",f"{challengeDir}/solutions"])


    # Write the files
    with open(f"{challengeDir}/README.md","w") as fp:
        log(f"Writing the Challenge to: {challengeDir}/README.md")
        # Write the answers at the top if we have em
        if len(answers) >= 2:
            fp.write("Part 1: `" + answers[0].text.split(' ')[-1][:-1] + "`\n\n")
            fp.write("Part 2: `" + answers[-1].text.split(' ')[-1][:-1] + "`\n\n")
        fp.write(markdown)


    r = aocRequest(f"/{args.year}/day/{args.day}/input")
    with open(f"{challengeDir}/input.txt","w") as fp:
        log(f"Writing the Input to: {challengeDir}/input.txt")
        fp.write(r.text)


if __name__ == "__main__":
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    main(args)
    print("Good Luck! \033[36m<3\033[0m")
