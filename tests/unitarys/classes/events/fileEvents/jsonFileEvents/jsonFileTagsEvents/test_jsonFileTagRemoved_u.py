"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTagRemoved
    target = JsonFileTarget()
    mothers = (FileTagRemoved, JsonFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "jsonFileTagsEvent",
        "event": "json file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tag removed event",
        "classDescription": "class contained all basic information/functinality of a json file tag removed event"
    }
