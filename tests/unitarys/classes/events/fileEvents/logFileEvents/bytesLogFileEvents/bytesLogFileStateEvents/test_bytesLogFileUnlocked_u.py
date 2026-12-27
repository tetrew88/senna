"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileUnlocked
    target = BytesLogFileTarget()
    mothers = (BytesFileUnlocked, LogFileUnlocked, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file unlocked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file unlocked event"
    }
