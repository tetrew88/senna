"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileCreated
    target = JsonLogFileTarget()
    mothers = (JsonFileCreated, LogFileCreated, JsonLogFileLifeCycleEvent)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleEvent",
        "event": "json log file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file created event",
        "classDescription": "class contained all basic information/functinality of a json log file created event"
    }
