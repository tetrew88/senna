"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTagAdded
    target = JsonLogFileTarget()
    mothers = (JsonFileTagAdded, LogFileTagAdded, JsonLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "jsonLogFileTagsEvent",
        "event": "json log file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tag added event",
        "classDescription": "class contained all basic information/functinality of a json log file tag added event"
    }
