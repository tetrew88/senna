"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileLocked
    target = JsonLogFileTarget()
    mothers = (JsonFileLocked, LogFileLocked, JsonLogFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateEvent",
        "event": "json log file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file locked event",
        "classDescription": "class contained all basic information/functinality of a json log file locked event"
    }
