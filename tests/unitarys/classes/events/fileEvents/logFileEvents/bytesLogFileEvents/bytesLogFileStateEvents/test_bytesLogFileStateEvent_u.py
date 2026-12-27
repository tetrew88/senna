"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileStateEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileStateEvent, LogFileStateEvent, BytesLogFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file state event",
        "classDescription": "class contained all basic information/functinality of a bytes log file state event"
    }
