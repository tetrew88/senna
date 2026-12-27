"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileStateEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileStateEvent, LogFileStateEvent, JsonLogFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file state event",
        "classDescription": "class contained all basic information/functinality of a json log file state event"
    }
