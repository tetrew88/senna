"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTagsEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileTagsEvent, LogFileTagsEvent, JsonLogFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonLogFileTagsEvent",
        "event": "json log file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tags event",
        "classDescription": "class contained all basic information/functinality of a json log file tags event"
    }
