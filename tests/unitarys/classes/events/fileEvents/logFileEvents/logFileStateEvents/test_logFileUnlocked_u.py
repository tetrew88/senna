"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileUnlocked
    target = LogFileTarget()
    mothers = (FileUnlocked, LogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateEvent",
        "event": "log file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file unlocked event",
        "classDescription": "class contained all basic information/functinality of a log file unlocked event"
    }
