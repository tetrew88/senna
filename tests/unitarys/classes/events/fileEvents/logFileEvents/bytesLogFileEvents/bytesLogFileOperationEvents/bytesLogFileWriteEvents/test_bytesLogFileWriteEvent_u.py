"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileWriteEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileWriteEvent, LogFileWriteEvent, BytesLogFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileWriteEvent",
        "event": "bytes log file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file write event",
        "classDescription": "class contained all basic information/functinality of a bytes log file write event"
    }
