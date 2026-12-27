"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFilePriorityChanged
    target = JsonLogFileTarget()
    mothers = (JsonFilePriorityChanged, LogFilePriorityChanged, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file priority changed event",
        "classDescription": "class contained all basic information/functinality of a json log file priority changed event"
    }
