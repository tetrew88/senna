"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileOperationEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileOperationEvent, LogFileOperationEvent, BytesLogFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileOperationEvent",
        "event": "bytes log file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file operation event",
        "classDescription": "class contained all basic information/functinality of all bytes log file operation event of the core"
    }
