"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileTagsUpdated
    target = JsonFileTarget()
    mothers = (FileTagsUpdated, JsonFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "jsonFileTagsEvent",
        "event": "json file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tags updated event",
        "classDescription": "class contained all basic information/functinality of a json file tags updated event"
    }
