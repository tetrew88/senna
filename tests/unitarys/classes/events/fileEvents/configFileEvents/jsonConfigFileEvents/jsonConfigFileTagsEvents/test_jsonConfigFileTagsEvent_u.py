"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTagsEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileTagsEvent, ConfigFileTagsEvent, JsonConfigFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "jsonConfigFileTagsEvent",
        "event": "json config file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file tags event",
        "classDescription": "class contained all basic information/functinality of a json config file tags event"
    }
