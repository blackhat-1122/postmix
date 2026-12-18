# Postmix

Plan a month of social posts from a human or AI-generated idea bank. Check the brand, reject repeated hooks and export drafts for review. Runs offline with Python 3.10+ and no dependencies.

## Try it

Download the source, extract it and open a terminal in the extracted directory.

```sh
python postmix.py example.json --start 2027-01-01 --days 10
python postmix.py example.json --start 2027-01-01 --days 10 --csv > calendar.csv
python postmix.py example.json --start 2027-01-01 --days 10 --prompt > brief.txt
python -m unittest -v
```

The example puts product posts on January 5 and 10. All other days build brand awareness. Copy the brief into your preferred AI assistant after reviewing the data. Postmix itself never contacts an AI provider or publishes posts.

## Bring your own ideas

Give a writer or model this instruction, replacing Example Coffee with your brand.

> Return only JSON with a brand string and an ideas array. For Example Coffee, write 24 educational or lifestyle hooks and 6 product hooks. Each object must have brand (exactly Example Coffee), kind (brand or product), format (such as reel or carousel) and hook (unique opening line). Use only the facts I supply.

Save the response as UTF-8 ideas.json. Run `python postmix.py ideas.json --start 2027-01-01`. Use - instead of a filename for stdin. Default is 30 consecutive calendar days with 20 percent product. Change with --days (1–366) and --product (0–100). Product count rounds to nearest, halves up. Product slots occur whenever the cumulative fraction reaches another whole post. Input order is preserved within each category. Surplus ideas are ignored after validation.

Errors exit with status 2. Supply more ideas if a category runs short. Hook matching ignores case and whitespace but cannot detect paraphrases. Brand validation checks labels only. Review facts, tone and permissions before sharing drafts.

## Contribute

Open an issue with anonymized input, expected output and Python version. Include a regression test with fixes. Never include client data or tokens.

## 0.1.0

Initial release with JSON, CSV, AI briefs and calendar validation. MIT licensed.
