# Bash `curl` Command - Transfer a URL

The `curl` command transfers data from or to a server using protocols such as HTTP, HTTPS and FTP.

## Basic usage

Prints the response body to the terminal:

```bash
curl <url>;
```

## Save to a file: `-O` and `-o`

- `-O` — save with the same name as the remote file.
- `-o <name>` — save with a name you choose.

```bash
curl -O https://example.com/index.html
curl -o page.html https://example.com
```

## Follow redirects: `-L`

`curl` does not follow redirects by default. Add `-L` for URLs that move to another location (such as `http` to `https`):

```bash
curl -L <url>;
```

## Headers only: `-I`

```bash
curl -I https://example.com
# HTTP/2 200
# content-type: text/html
# ...
```

The first line is the status code (`200` OK, `404` not found, `301` redirect).

## Send data: `-d`

Sends a `POST` request with the given data:

```bash
curl -d "name=Ada" <url>;
```

## Authentication: `-u`

```bash
curl -u <user> <url>;
```

Leave out `:<password>` and `curl` will ask for it, so the password does not end up in your shell history.

## Quiet mode: `-s`

Hides the progress bar. Useful in scripts and pipes:

```bash
curl -s https://example.com | grep title
```

**Remember:** `curl` prints to the terminal and `wget` saves to a file by default.

Reference: [curl manual](https://curl.se/docs/manpage.html).
