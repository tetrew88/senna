"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileUnlocked
    target = JsonLogFileTarget()
    mothers = (JsonFileUnlocked, LogFileUnlocked, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file unlocked event",
        "classDescription": "class contained all basic information/functinality of a json log file unlocked event"
    }
