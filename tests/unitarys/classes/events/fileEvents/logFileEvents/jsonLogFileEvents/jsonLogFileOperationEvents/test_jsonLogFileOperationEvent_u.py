"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileOperationEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileOperationEvent, LogFileOperationEvent, JsonLogFileEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileOperationEvent",
        "event": "json log file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file operation event",
        "classDescription": "class contained all basic information/functinality of all json log file operation event of the core"
    }
