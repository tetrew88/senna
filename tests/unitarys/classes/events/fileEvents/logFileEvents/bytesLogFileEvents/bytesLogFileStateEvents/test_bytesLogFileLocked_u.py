"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileLocked
    target = BytesLogFileTarget()
    mothers = (BytesFileLocked, LogFileLocked, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file locked event",
        "classDescription": "class contained all basic information/functinality of a bytes log file locked event"
    }
