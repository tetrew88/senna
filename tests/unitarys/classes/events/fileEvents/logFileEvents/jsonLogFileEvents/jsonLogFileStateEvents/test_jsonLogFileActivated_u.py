"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileActivated
    target = JsonLogFileTarget()
    mothers = (JsonFileActivated, LogFileActivated, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file activated event",
        "classDescription": "class contained all basic information/functinality of a json log file activated event"
    }
