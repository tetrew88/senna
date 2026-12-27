"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileInspected
    target = JsonConfigFileTarget()
    mothers = (JsonFileInspected, ConfigFileInspected, JsonConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file inspected event",
        "classDescription": "class contained all basic information/functinality of a json config file inspected event"
    }
