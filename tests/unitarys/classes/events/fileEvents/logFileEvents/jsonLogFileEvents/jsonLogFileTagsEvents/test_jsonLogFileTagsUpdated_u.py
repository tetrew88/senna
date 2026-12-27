"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileTagsUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileTagsUpdated, LogFileTagsUpdated, JsonLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "jsonLogFileTagsEvent",
        "event": "json log file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file tags updated event",
        "classDescription": "class contained all basic information/functinality of a json log file tags updated event"
    }
