# Bash `zip` Command - Package and Compress Files

The `zip` command packages and compresses files into a ZIP archive. ZIP files open on Windows, macOS and Linux.

```bash
zip <zip_filename> <filename>;
```

## Zip a directory: `-r`

Without `-r`, `zip` adds only the folder itself and none of its contents:

```bash
zip -r <zip_filename> <folder>;
```

```bash
zip -r all.zip project
#   adding: project/ (stored 0%)
#   adding: project/a.txt (stored 0%)
#   ...
```

## Exclude files: `-x`

```bash
zip -r <zip_filename> <folder> -x "*.log"
```

Quote the pattern so the shell does not expand it.

## Password protect: `-e`

Asks for a password and encrypts the contents:

```bash
zip -e <zip_filename> <filename>;
```

ZIP's standard encryption is weak, so do not rely on it for sensitive data.

## Delete from an archive: `-d`

```bash
zip -d <zip_filename> <filename>;
```

## Adding to an existing archive

Running `zip` on an existing `.zip` adds or replaces files in it. Use `-u` to only update files that changed.

**Remember:** to look inside a ZIP, use `unzip -l <zip_filename>`.

Reference: [Info-ZIP zip manual](https://linux.die.net/man/1/zip).
