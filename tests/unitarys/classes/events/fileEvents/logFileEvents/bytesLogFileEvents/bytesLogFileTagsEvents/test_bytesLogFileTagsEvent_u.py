"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTagsEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileTagsEvent, LogFileTagsEvent, BytesLogFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesLogFileTagsEvent",
        "event": "bytes log file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tags event",
        "classDescription": "class contained all basic information/functinality of a bytes log file tags event"
    }
