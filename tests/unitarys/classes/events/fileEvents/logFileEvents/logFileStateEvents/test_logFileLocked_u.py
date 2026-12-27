"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileLocked
    target = LogFileTarget()
    mothers = (FileLocked, LogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateEvent",
        "event": "log file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file locked event",
        "classDescription": "class contained all basic information/functinality of a log file locked event"
    }
