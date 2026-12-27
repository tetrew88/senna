"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileAppended
    target = JsonLogFileTarget()
    mothers = (JsonFileAppended, LogFileAppended, JsonLogFileWriteEvent)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonLogFileWriteEvent",
        "event": "json log file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file appended event",
        "classDescription": "class contained all basic information/functinality of a json log file appended event"
    }
