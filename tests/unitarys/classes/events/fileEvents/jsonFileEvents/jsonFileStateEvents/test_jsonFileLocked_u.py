"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileLocked
    target = JsonFileTarget()
    mothers = (FileLocked, JsonFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateEvent",
        "event": "json file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file locked event",
        "classDescription": "class contained all basic information/functinality of a json file locked event"
    }
