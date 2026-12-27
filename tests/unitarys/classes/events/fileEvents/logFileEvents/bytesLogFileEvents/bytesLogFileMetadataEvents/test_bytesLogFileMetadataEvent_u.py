"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileMetadataEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileMetadataEvent, LogFileMetadataEvent, BytesLogFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "bytesLogFileMetadataEvent",
        "event": "bytes log file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file metadata event",
        "classDescription": "class contained all basic information/functinality of a bytes log file metadata event"
    }
