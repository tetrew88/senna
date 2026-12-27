"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileRead
    target = BytesLogFileTarget()
    mothers = (BytesFileRead, LogFileRead, BytesLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file read event",
        "classDescription": "class contained all basic information/functinality of a bytes log file read event"
    }
