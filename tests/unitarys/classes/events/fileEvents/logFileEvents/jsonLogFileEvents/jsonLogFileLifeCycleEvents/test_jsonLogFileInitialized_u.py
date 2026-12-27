"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileInitialized
    target = JsonLogFileTarget()
    mothers = (JsonFileInitialized, LogFileInitialized, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file initialized event",
        "classDescription": "class contained all basic information/functinality of a json log file initialized event"
    }
