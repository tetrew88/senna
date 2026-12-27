"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileModificationDenied
    target = JsonLogFileTarget()
    mothers = (JsonFileModificationDenied, LogFileModificationDenied, JsonLogFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of json log file modification denied event",
        "classDescription": "class contained all basic information/functinality of a json log file modification denied event"
    }
