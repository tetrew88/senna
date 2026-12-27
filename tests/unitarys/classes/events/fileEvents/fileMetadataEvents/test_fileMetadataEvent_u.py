"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileMetadataEvent
    target = FileTarget()
    mothers = (ClassMetadataEvent, FileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "fileMetadataEvent",
        "event": "file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file metadata event",
        "classDescription": "class contained all basic information/functinality of a file metadata event"
    }
