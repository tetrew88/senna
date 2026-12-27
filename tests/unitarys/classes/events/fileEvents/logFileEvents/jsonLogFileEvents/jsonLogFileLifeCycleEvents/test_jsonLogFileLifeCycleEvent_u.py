"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileLifeCycleEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileLifeCycleEvent, LogFileLifeCycleEvent, JsonLogFileEvent)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file life cycle event",
        "classDescription": "class contained all basic information/functinality of a json log file life cycle event"
    }
