"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileMetadataEvent
    target = BytesFileTarget()
    mothers = (FileMetadataEvent, BytesFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesFileMetadataEvent",
        "event": "bytes file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file metadata event",
        "classDescription": "class contained all basic information/functinality of a bytes file metadata event"
    }
