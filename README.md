# YouTube Playlist Downloader

A command-line utility built with Python for downloading YouTube playlists as **MP3** or **MP4** using `yt-dlp` and `ffmpeg`.

## Features

* Download an entire YouTube playlist.
* Export playlists as **MP3** or **MP4**.
* Prevent duplicate downloads using a local cache.
* Configure output directory through a `.env` file.
* Simple command-line interface.

## Requirements

* Python 3.10+
* `ffmpeg`
* `yt-dlp`

## Installation

1. Clone the repository.

   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. Install the project dependencies.

   ```bash
   pip install -r requirements.txt
   ```

3. Install **FFmpeg**.

4. Locate the FFmpeg executable.

   **Windows**

   ```bash
   where ffmpeg
   ```

   **Linux / macOS**

   ```bash
   which ffmpeg
   ```

5. Create a `.env` file in the project root.

   ```env
   FFMPEG=<path-to-ffmpeg>
   DIR_SAVE=<directory-to-save-downloads>
   ```

## Usage

Run the application from the command line:

```bash
python main.py
```

The application will prompt you to enter:

* YouTube playlist URL
* Output format (`mp3` or `mp4`)

Downloaded files will be saved to the directory configured in `DIR_SAVE`.

## Project Structure

```text
.
├── logs/
├── src/
├── config/
├── .env
├── main.py
├── requirements.txt
└── README.md
```

## Limitations

* The download cache is URL-based.
* If a downloaded file is manually deleted, the cache must also be updated to allow downloading it again.
* Download behavior for unavailable, private, or region-restricted videos depends on `yt-dlp`.

## Built With

* Python
* yt-dlp
* FFmpeg

## License

This project is licensed under the MIT License.
