"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileActivated
    target = LogFileTarget()
    mothers = (FileActivated, LogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateEvent",
        "event": "log file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file activated event",
        "classDescription": "class contained all basic information/functinality of a log file activated event"
    }
