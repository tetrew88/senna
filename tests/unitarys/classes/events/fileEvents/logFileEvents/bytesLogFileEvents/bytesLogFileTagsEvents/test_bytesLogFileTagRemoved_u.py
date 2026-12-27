"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTagRemoved
    target = BytesLogFileTarget()
    mothers = (BytesFileTagRemoved, LogFileTagRemoved, BytesLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "bytesLogFileTagsEvent",
        "event": "bytes log file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file tag removed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file tag removed event"
    }
