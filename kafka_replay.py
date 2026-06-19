"""Replay device.telemetry.raw frames from telemetry-lake into a local kafka.

WIP: only handles JSON, but the topic is protobuf. I'll fix that after
the offsite. -- priya
"""
import json

TOPIC = "device.telemetry.raw"
BUCKET = "telemetry-lake"


def replay(date):
    frames = json.load(open(f"s3://{BUCKET}/{date}/frames.json"))
    for f in frames:
        produce(TOPIC, f)


def produce(topic, frame):
    raise NotImplementedError  # gave up here
