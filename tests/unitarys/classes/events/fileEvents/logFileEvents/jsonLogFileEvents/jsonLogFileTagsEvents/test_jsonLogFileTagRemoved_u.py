"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTagRemoved
    target = JsonLogFileTarget()
    mothers = (JsonFileTagRemoved, LogFileTagRemoved, JsonLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "jsonLogFileTagsEvent",
        "event": "json log file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tag removed event",
        "classDescription": "class contained all basic information/functinality of a json log file tag removed event"
    }
