# <img src="icon.svg" alt="" width="32" align="absmiddle"> Get Tabs Tool

A small Mac command that lists every open Safari tab as JSON, so a script or an AI assistant can use what you're currently reading.

```console
$ uv run get_tabs_tool.py
[
  {
    "title": "Example Domain",
    "url": "https://example.com/"
  }
]
```

## Why

Copying links out of Safari one at a time is slow when you want to save, sort, or ask an AI assistant about everything you have open. This hands over the whole list at once, in a format other programs can read.

It only reads titles and addresses. It doesn't read page contents, change any tabs, or send anything anywhere itself. Any program you connect it to will see the full list, so keep that in mind with private tabs.

## Try it

You need a Mac with Safari, Python 3.12 or newer, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/GoWithitRoger/get-tabs-tool.git
cd get-tabs-tool
uv run get_tabs_tool.py
```

The first time, macOS asks whether your terminal may control Safari. You can change the answer later in **System Settings → Privacy & Security → Automation**.

If Safari isn't running, the result is an empty list. Errors are printed as JSON too, with exit status 1.

## Use it from Gemini CLI

[`discover_tools.sh`](discover_tools.sh) describes the tool and [`call_tool.sh`](call_tool.sh) runs it. Set Gemini CLI's tool discovery command and tool call command to the full paths of those two files. This may change with Gemini CLI releases; the command above works without it.

## Development

The tests don't need Safari:

```bash
python3 -m unittest discover -s tests
```

## About

I decided what this should do and directed AI coding agents to write it.

## License

MIT. See [LICENSE](LICENSE).
