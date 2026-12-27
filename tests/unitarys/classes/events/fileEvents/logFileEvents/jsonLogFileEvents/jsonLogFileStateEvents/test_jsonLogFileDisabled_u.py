"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileDisabled
    target = JsonLogFileTarget()
    mothers = (JsonFileDisabled, LogFileDisabled, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file disabled event",
        "classDescription": "class contained all basic information/functinality of a json log file disabled event"
    }
