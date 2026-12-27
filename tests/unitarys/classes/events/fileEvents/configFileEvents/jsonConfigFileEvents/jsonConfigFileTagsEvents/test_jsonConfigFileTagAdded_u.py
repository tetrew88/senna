"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTagAdded
    target = JsonConfigFileTarget()
    mothers = (JsonFileTagAdded, ConfigFileTagAdded, JsonConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "jsonConfigFileTagsEvent",
        "event": "json config file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file tag added event",
        "classDescription": "class contained all basic information/functinality of a json config file tag added event"
    }
