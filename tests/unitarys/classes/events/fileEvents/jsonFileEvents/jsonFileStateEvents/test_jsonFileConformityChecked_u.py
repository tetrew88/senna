"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileConformityChecked
    target = JsonFileTarget()
    mothers = (FileConformityChecked, JsonFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateEvent",
        "event": "json file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a json file conformity checked event"
    }
