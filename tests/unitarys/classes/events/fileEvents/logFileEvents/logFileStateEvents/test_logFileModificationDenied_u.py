"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileModificationDenied
    target = LogFileTarget()
    mothers = (FileModificationDenied, LogFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "logFileStateEvent",
        "event": "log file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of log file modification denied event",
        "classDescription": "class contained all basic information/functinality of a log file modification denied event"
    }
