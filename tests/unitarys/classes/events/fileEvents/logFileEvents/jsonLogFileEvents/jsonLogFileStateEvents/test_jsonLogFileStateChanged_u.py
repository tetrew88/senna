"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileStateChanged
    target = JsonLogFileTarget()
    mothers = (JsonFileStateChanged, LogFileStateChanged, JsonLogFileStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file state changed event",
        "classDescription": "class contained all basic information/functinality of a json log file state changed event"
    }
