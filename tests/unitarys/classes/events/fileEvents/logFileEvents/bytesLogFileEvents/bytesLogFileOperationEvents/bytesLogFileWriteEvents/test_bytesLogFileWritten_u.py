"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileWritten
    target = BytesLogFileTarget()
    mothers = (BytesFileWritten, LogFileWritten, BytesLogFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesLogFileWriteEvent",
        "event": "bytes log file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file written event",
        "classDescription": "class contained all basic information/functinality of a bytes log file written event"
    }
