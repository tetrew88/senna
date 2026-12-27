"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTagsEvent
    target = JsonFileTarget()
    mothers = (FileTagsEvent, JsonFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonFileTagsEvent",
        "event": "json file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tags event",
        "classDescription": "class contained all basic information/functinality of a json file tags event"
    }
