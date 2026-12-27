"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileTagsUpdated
    target = JsonConfigFileTarget()
    mothers = (JsonFileTagsUpdated, ConfigFileTagsUpdated, JsonConfigFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "jsonConfigFileTagsEvent",
        "event": "json config file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file tags updated event",
        "classDescription": "class contained all basic information/functinality of a json config file tags updated event"
    }
