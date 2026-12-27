"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFilePriorityChanged
    target = LogFileTarget()
    mothers = (FilePriorityChanged, LogFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "logFileStateEvent",
        "event": "log file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file priority changed event",
        "classDescription": "class contained all basic information/functinality of a log file priority changed event"
    }
