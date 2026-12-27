"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileMetadataEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileMetadataEvent, LogFileMetadataEvent, JsonLogFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file metadata event",
        "classDescription": "class contained all basic information/functinality of a json log file metadata event"
    }
