"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAppended
    target = BytesLogFileTarget()
    mothers = (BytesFileAppended, LogFileAppended, BytesLogFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesLogFileWriteEvent",
        "event": "bytes log file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file appended event",
        "classDescription": "class contained all basic information/functinality of a bytes log file appended event"
    }
