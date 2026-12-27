"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileInspected
    target = JsonFileTarget()
    mothers = (FileInspected, JsonFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonFileAccessEvent",
        "event": "json file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file inspected event",
        "classDescription": "class contained all basic information/functinality of a json file inspected event"
    }
