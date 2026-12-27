"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTagRemoved
    target = JsonConfigFileTarget()
    mothers = (JsonFileTagRemoved, ConfigFileTagRemoved, JsonConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "jsonConfigFileTagsEvent",
        "event": "json config file tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file tag removed event",
        "classDescription": "class contained all basic information/functinality of a json config file tag removed event"
    }
