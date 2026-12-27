"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileActivated
    target = JsonFileTarget()
    mothers = (FileActivated, JsonFileStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateEvent",
        "event": "json file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file activated event",
        "classDescription": "class contained all basic information/functinality of a json file activated event"
    }
