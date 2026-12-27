"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileValidityChecked
    target = JsonFileTarget()
    mothers = (JsonFileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonFileAccessEvent",
        "event": "json file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file validity checked event",
        "classDescription": "class contained all basic information/functinality of a json file validity checked event"
    }
