"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileWriteEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileWriteEvent, LogFileWriteEvent, JsonLogFileOperationEvent)
    defaultValues = {
        "fileAction": "",
        "eventType": "jsonLogFileWriteEvent",
        "event": "json log file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file write event",
        "classDescription": "class contained all basic information/functinality of a json log file write event"
    }
