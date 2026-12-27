"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileConformityChecked
    target = JsonLogFileTarget()
    mothers = (JsonFileConformityChecked, LogFileConformityChecked, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a json log file conformity checked event"
    }
