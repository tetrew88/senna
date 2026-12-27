"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileConformityChecked
    target = LogFileTarget()
    mothers = (FileConformityChecked, LogFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateEvent",
        "event": "log file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a log file conformity checked event"
    }
