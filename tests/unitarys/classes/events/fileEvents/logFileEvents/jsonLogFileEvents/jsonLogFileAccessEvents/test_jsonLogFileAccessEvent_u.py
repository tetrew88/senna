"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAccessEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileAccessEvent, LogFileAccessEvent, JsonLogFileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonLogFileAccessEvent",
        "event": "json log file access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file access event",
        "classDescription": "class contained all basic information/functinality of a json log file access event"
    }
