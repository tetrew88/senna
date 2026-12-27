"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileMetadataEvent
    target = JsonFileTarget()
    mothers = (FileMetadataEvent, JsonFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonFileMetadataEvent",
        "event": "json file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file metadata event",
        "classDescription": "class contained all basic information/functinality of a json file metadata event"
    }
