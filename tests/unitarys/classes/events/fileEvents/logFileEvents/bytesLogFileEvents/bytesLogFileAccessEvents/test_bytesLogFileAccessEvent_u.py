"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAccessEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileAccessEvent, LogFileAccessEvent, BytesLogFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file access event",
        "classDescription": "class contained all basic information/functinality of a bytes log file access event"
    }
