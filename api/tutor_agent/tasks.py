from celery import shared_task
from api.celery import app

from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

import json
import os


@shared_task
def inference_ai():

    print("Worked!")