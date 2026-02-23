#!/usr/bin/env python3
"""
MyVideoCLI - A command-line video editor for shorts
Merge multiple videos and add captions
"""

import click
import json
import os
from pathlib import Path
from moviepy.editor import VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip
from typing import List


def get_video_files(source: str) -> List[str]:
    """Get list of video files from a directory or files list"""
    video_extensions = {'.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv'}
    files = []
    
    source_path = Path(source)
    
    # If it's a directory, get all video files from it
    if source_path.is_dir():
        files = sorted([str(f) for f in source_path.iterdir() 
                       if f.suffix.lower() in video_extensions])
    # If it's a file, add it
    elif source_path.is_file() and source_path.suffix.lower() in video_extensions:
        files = [source]
    
    return files


def merge_videos(video_files: List[str], output_file: str = "output.mov") -> None:
    """Merge multiple video files into one"""
    if not video_files:
        raise ValueError("No video files found to merge")
    
    click.echo(f"Found {len(video_files)} video(s) to merge...")
    
    # Load video clips
    clips = []
    for video_file in video_files:
        try:
            click.echo(f"Loading: {video_file}")
            clip = VideoFileClip(video_file)
            clips.append(clip)
        except Exception as e:
            click.echo(f"Error loading {video_file}: {e}", err=True)
            continue
    
    if not clips:
        raise ValueError("No valid video files could be loaded")
    
    # Concatenate clips
    click.echo("Merging videos...")
    final_clip = concatenate_videoclips(clips)
    
    # Write result
    click.echo(f"Writing output to {output_file}...")
    final_clip.write_videofile(output_file, verbose=False, logger=None)
    
    # Close clips
    for clip in clips:
        clip.close()
    final_clip.close()
    
    click.echo(f"✓ Merge complete! Output: {output_file}")


def add_captions(video_file: str, captions_file: str, output_file: str = "output.mov") -> None:
    """Add captions to a video from a JSON file"""
    
    # Load captions
    try:
        with open(captions_file, 'r') as f:
            captions_data = json.load(f)
    except Exception as e:
        raise ValueError(f"Error loading captions file: {e}")
    
    click.echo(f"Loading video: {video_file}")
    video = VideoFileClip(video_file)
    
    # Create text clips for each caption
    text_clips = []
    for caption in captions_data.get('captions', []):
        start_time = caption.get('start', 0)
        end_time = caption.get('end', start_time + 3)
        text = caption.get('text', '')
        
        if not text:
            continue
        
        click.echo(f"Adding caption at {start_time}s: {text[:50]}...")
        
        # Create text clip
        txt_clip = TextClip(
            text,
            fontsize=70,
            color='white',
            font='Arial',
            method='caption',
            size=(video.w, None),
            stroke_color='black',
            stroke_width=2
        ).set_position('bottom').set_duration(end_time - start_time).set_start(start_time)
        
        text_clips.append(txt_clip)
    
    # Composite video with text
    click.echo("Compositing captions onto video...")
    final_video = CompositeVideoClip([video] + text_clips)
    
    # Write result
    click.echo(f"Writing output to {output_file}...")
    final_video.write_videofile(output_file, verbose=False, logger=None)
    
    # Close clips
    video.close()
    final_video.close()
    
    click.echo(f"✓ Caption complete! Output: {output_file}")


@click.group()
def cli():
    """MyVideoCLI - Video editor for shorts"""
    pass


@cli.command()
@click.argument('sources', nargs=-1, required=True)
@click.option('--output', '-o', default='output.mov', help='Output file path')
def merge(sources, output):
    """Merge multiple video files or directories
    
    Examples:
        python myvideocli.py merge video1.mp4 video2.mp4
        python myvideocli.py merge ./videos/
        python myvideocli.py merge video1.mp4 ./folder/ video3.mp4 -o result.mov
    """
    all_files = []
    
    for source in sources:
        files = get_video_files(source)
        all_files.extend(files)
    
    if not all_files:
        click.echo("Error: No video files found", err=True)
        return
    
    try:
        merge_videos(all_files, output)
    except Exception as e:
        click.echo(f"Error during merge: {e}", err=True)


@cli.command()
@click.argument('captions_file')
@click.option('--video', '-v', required=True, help='Input video file')
@click.option('--output', '-o', default='output.mov', help='Output file path')
def captions(captions_file, video, output):
    """Add captions to a video
    
    Example:
        python myvideocli.py captions captions.json --video input.mp4
    """
    try:
        add_captions(video, captions_file, output)
    except Exception as e:
        click.echo(f"Error adding captions: {e}", err=True)


if __name__ == '__main__':
    cli()
