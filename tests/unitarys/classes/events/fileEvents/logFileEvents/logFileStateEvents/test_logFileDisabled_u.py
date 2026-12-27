"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileDisabled
    target = LogFileTarget()
    mothers = (FileDisabled, LogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateEvent",
        "event": "log file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file disabled event",
        "classDescription": "class contained all basic information/functinality of a log file disabled event"
    }
