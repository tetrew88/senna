"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileModificationDenied
    target = JsonFileTarget()
    mothers = (FileModificationDenied, JsonFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "jsonFileStateEvent",
        "event": "json file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of json file modification denied event",
        "classDescription": "class contained all basic information/functinality of a json file modification denied event"
    }
