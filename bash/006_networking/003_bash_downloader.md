# Bash `wget` Command - Non-Interactive Network Downloader

The `wget` command downloads files from the web. It can handle single files, batch downloads and even entire websites.

## Basic usage

Saves the file in the current directory with its remote name:

```bash
wget <url>;
```

If the file already exists, `wget` saves the new one as `index.html.1`, `index.html.2` and so on.

## Choose the file name: `-O`

```bash
wget -O page.html https://example.com
```

## Resume a download: `-c`

Continues a partially downloaded file. Useful for interrupted downloads:

```bash
wget -c <url>;
```

## Quiet and background: `-q` and `-b`

- `-q` — quiet mode, no output.
- `-b` — run in the background. Progress is written to `wget-log`, which is useful for long downloads.

```bash
wget -b <url>;
```

## Download from a list: `-i`

Put one URL per line in a file:

```bash
wget -i <filename>;
```

## Limit speed: `--limit-rate`

Useful for managing bandwidth. The value accepts suffixes like `k` and `m`:

```bash
wget --limit-rate=200k <url>;
```

## Download a whole site: `-r`

`-r` downloads recursively and creates a folder named after the site. Limit it with `-l <depth>`, since it can download a lot:

```bash
wget -r -l 1 <url>;
```

**Remember:** `--option=value` needs an `=`, while short options like `-O` take a space.

Reference: [GNU Wget manual](https://www.gnu.org/software/wget/manual/wget.html).
