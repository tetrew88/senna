"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileValidityChecked
    target = JsonLogFileTarget()
    mothers = (JsonFileValidityChecked, LogFileValidityChecked, JsonLogFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file validity checked event",
        "classDescription": "class contained all basic information/functinality of a json log file validity checked event"
    }
