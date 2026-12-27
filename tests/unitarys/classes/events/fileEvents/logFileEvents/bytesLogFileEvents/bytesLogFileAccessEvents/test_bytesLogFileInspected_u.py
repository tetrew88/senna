"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileInspected
    target = BytesLogFileTarget()
    mothers = (BytesFileInspected, LogFileInspected, BytesLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file inspected event",
        "classDescription": "class contained all basic information/functinality of a bytes log file inspected event"
    }
