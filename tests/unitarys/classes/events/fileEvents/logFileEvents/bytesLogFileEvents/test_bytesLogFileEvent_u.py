"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileEvent, LogFileEvent)
    defaultValues = {
        "eventType": "bytesLogFileEvent",
        "event": "bytes log file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file event",
        "classDescription": "class contained all basic information/functinality of all bytes log file event of the core"
    }
