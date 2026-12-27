"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileExpired
    target = JsonLogFileTarget()
    mothers = (JsonFileExpired, LogFileExpired, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file expired event",
        "classDescription": "class contained all basic information/functinality of a json log file expired event"
    }
