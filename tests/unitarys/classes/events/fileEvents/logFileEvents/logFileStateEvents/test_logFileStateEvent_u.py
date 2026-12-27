"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileStateEvent
    target = LogFileTarget()
    mothers = (FileStateEvent, LogFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "logFileStateEvent",
        "event": "log file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file state event",
        "classDescription": "class contained all basic information/functinality of a log file state event"
    }
