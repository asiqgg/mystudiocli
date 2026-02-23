# MyVideoCLI - Video Editor for Shorts

A powerful command-line tool for editing short-form videos. Merge multiple video files and add captions from JSON files.

## Features

- **Merge Videos**: Combine multiple video files or all videos from a directory into a single file
- **Add Captions**: Add timed captions to videos from a JSON configuration file
- **Command-line Interface**: Easy-to-use CLI with multiple options
- **Flexible Input**: Accept individual files, multiple files, or entire directories

## Installation

### Prerequisites

- Python 3.8+
- FFmpeg (required by moviepy)

### Setup

1. **Create and activate virtual environment**:
```bash
python -m venv venv
source ./venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Upgrade pip**:
```bash
python -m pip install --upgrade pip
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Usage

### Merge Videos

Merge multiple video files or all videos from a directory:

```bash
# Merge specific files
python myvideocli.py merge video1.mp4 video2.mp4 video3.mp4

# Merge all videos from a directory
python myvideocli.py merge ./videos/

# Merge mixed files and directories
python myvideocli.py merge video1.mp4 ./folder/ video3.mp4

# Specify custom output file
python myvideocli.py merge video1.mp4 video2.mp4 -o my_merged_video.mov
python myvideocli.py merge ./videos/ --output result.mov
```

**Output**: Defaults to `output.mov` in the current directory

### Add Captions

Add captions to a video using a JSON file:

```bash
python myvideocli.py captions captions.json --video input.mp4

# Specify custom output file
python myvideocli.py captions captions.json --video input.mp4 --output captioned_video.mov
```

## Captions JSON Format

Create a `captions.json` file with the following structure:

```json
{
  "captions": [
    {
      "start": 0,
      "end": 3,
      "text": "Welcome to my video!"
    },
    {
      "start": 3,
      "end": 6,
      "text": "This is the second caption"
    },
    {
      "start": 6,
      "end": 9,
      "text": "Thanks for watching!"
    }
  ]
}
```

**Fields**:
- `start`: Start time in seconds (float)
- `end`: End time in seconds (float)
- `text`: Caption text to display

See `example_captions.json` for a complete example.

## Examples

### Example 1: Merge videos in a folder
```bash
python myvideocli.py merge ./my_shorts/ -o combined.mov
```

### Example 2: Merge specific videos and add captions
```bash
# First merge
python myvideocli.py merge intro.mp4 content.mp4 outro.mp4 -o merged.mov

# Then add captions
python myvideocli.py captions captions.json -v merged.mov -o final.mov
```

### Example 3: Batch processing
```bash
# Create captions for a specific video
python myvideocli.py captions subs.json --video final.mov --output final_with_subs.mov
```

## Supported Video Formats

- MP4
- MOV
- AVI
- MKV
- FLV
- WMV

## Troubleshooting

### FFmpeg not found
Make sure FFmpeg is installed and available in your PATH:
```bash
# macOS (with Homebrew)
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows (with choco)
choco install ffmpeg
```

### Memory issues with large files
For very large video files, consider:
1. Splitting videos into smaller chunks first
2. Reducing video resolution before merging
3. Using hardware acceleration if available

### Caption positioning
Captions are displayed at the bottom of the video in white text with black stroke for better visibility.

## License

MIT

## Contributing

Feel free to submit issues and enhancement requests!