# AI Agents in 1 Hour

Build your own AI agent in Python, line by line. It searches Wikipedia, reads the best page, writes a report, and asks for your permission before it saves the file.

These are the finished files from the video **How to Build an AI Agent with Python in 1 Hour (Beginner Tutorial)** by [Ashu Coding Lab](https://www.ashucodinglab.com).

## What is inside?

| File | What it does |
|---|---|
| [`agent.py`](agent.py) | The agent: model, rules, tools, loop, memory, permission and chat |
| [`wiki.py`](wiki.py) | Two tools: search Wikipedia and read a page |
| [`requirements.txt`](requirements.txt) | The three packages, in the versions from the video |
| [`.env.example`](.env.example) | Shows how your `.env` file must look |
| [`.gitignore`](.gitignore) | Keeps your key, the virtual environment and your reports off GitHub |

## Start the agent

You need Python and a free [Gemini API key](https://aistudio.google.com/apikey).

**1. Download the files.** Click the green **Code** button, then **Download ZIP**. Unzip it and open the folder in VS Code.

**2. Create the virtual environment**

Mac:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Add your key.** Create a file with the name `.env` and write this line in it, with your own key:

```
GEMINI_API_KEY=your_key_here
```

Never share this file. The `.gitignore` keeps it off GitHub.

**5. Start the agent**

```bash
python agent.py
```

## Try it

```
Research the 2026 World Cup final and write me a report.
```

The agent shows you the report first. Type `yes` to save it in the folder `reports`, or `no` to refuse. Type `new` for a new conversation and `exit` to stop.

## If something does not work

| Message | What to do |
|---|---|
| The limit is reached | Wait a minute. The free tier allows only a certain number of requests per minute and per day. |
| Please check your API key and the model name | Check the line in your `.env` file, and that the file is in the same folder as `agent.py`. |
| No module named ... | Activate the virtual environment, then install the packages again. |

## More free courses

Website: [ashucodinglab.com](https://ashucodinglab.com)
