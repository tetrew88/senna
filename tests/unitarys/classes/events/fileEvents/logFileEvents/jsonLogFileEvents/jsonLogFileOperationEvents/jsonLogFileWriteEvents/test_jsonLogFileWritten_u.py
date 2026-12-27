"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileWritten
    target = JsonLogFileTarget()
    mothers = (JsonFileWritten, LogFileWritten, JsonLogFileWriteEvent)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonLogFileWriteEvent",
        "event": "json log file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file written event",
        "classDescription": "class contained all basic information/functinality of a json log file written event"
    }
