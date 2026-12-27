"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileStateChanged
    target = LogFileTarget()
    mothers = (FileStateChanged, LogFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "logFileStateEvent",
        "event": "log file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file state changed event",
        "classDescription": "class contained all basic information/functinality of a log file state changed event"
    }
