"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileStateChanged
    target = BytesLogFileTarget()
    mothers = (BytesFileStateChanged, LogFileStateChanged, BytesLogFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file state changed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file state changed event"
    }
