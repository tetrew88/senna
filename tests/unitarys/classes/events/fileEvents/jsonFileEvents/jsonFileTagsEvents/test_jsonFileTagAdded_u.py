"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTagAdded
    target = JsonFileTarget()
    mothers = (FileTagAdded, JsonFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "jsonFileTagsEvent",
        "event": "json file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tag added event",
        "classDescription": "class contained all basic information/functinality of a json file tag added event"
    }
