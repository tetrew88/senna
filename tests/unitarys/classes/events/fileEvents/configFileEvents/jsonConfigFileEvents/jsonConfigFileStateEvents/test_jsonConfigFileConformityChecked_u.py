"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileConformityChecked
    target = JsonConfigFileTarget()
    mothers = (JsonFileConformityChecked, ConfigFileConformityChecked, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a json config file conformity checked event"
    }
