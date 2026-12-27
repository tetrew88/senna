"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileValidityChecked
    target = BytesLogFileTarget()
    mothers = (LogFileValidityChecked, BytesLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesLogFileAccessEvent",
        "event": "bytes log file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file validity checked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file validity checked event"
    }
