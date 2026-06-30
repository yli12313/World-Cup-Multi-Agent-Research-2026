from datetime import date
from dotenv import load_dotenv; load_dotenv()
import anthropic

from awards import AWARDS
from researcher import research_award
from concurrent.futures import ThreadPoolExecutor

from synthesizer import write_report
from pdf import save_pdf

def main():
    client = anthropic.Anthropic()
    today = date.today().isoformat()

    briefs = {}
    with ThreadPoolExecutor(max_workers=5) as pool:
        # Launch all five researchers at once. submit() returns immediately with a
        # "future" (a handle to a result that isn't ready yet); it does NOT wait.
        future_to_award = {
            pool.submit(research_award, client, award, today): award
            for award in AWARDS
        }
        # Now collect results. future.result() blocks until THAT agent is done,
        # but all five are already running concurrently in the background.
        for future in future_to_award:
            award = future_to_award[future]
            briefs[award["name"]] = future.result()
            print(f"Done: {award['name']}")

    print("\nSynthesizing final report...")
    report = write_report(client, briefs, today)

    with open("report.md", "w") as f:
        f.write(report)
    save_pdf(report, "report.pdf")
    print("Wrote report.md and report.pdf")

if __name__ == "__main__":
    main()
