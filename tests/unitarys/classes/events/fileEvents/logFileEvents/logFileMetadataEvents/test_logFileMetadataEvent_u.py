"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileMetadataEvent
    target = LogFileTarget()
    mothers = (FileMetadataEvent, LogFileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "logFileMetadataEvent",
        "event": "log file metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file metadata event",
        "classDescription": "class contained all basic information/functinality of a log file metadata event"
    }
