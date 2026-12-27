"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileInspected
    target = JsonLogFileTarget()
    mothers = (JsonFileInspected, LogFileInspected, JsonLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file inspected event",
        "classDescription": "class contained all basic information/functinality of a json log file inspected event"
    }
