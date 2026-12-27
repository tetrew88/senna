"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileEvent, LogFileEvent)
    defaultValues = {
        "eventType": "jsonLogFileEvent",
        "event": "json log file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file event",
        "classDescription": "class contained all basic information/functinality of all json log file event of the core"
    }
