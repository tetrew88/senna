"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFilePriorityChanged
    target = BytesLogFileTarget()
    mothers = (BytesFilePriorityChanged, LogFilePriorityChanged, BytesLogFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file priority changed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file priority changed event"
    }
