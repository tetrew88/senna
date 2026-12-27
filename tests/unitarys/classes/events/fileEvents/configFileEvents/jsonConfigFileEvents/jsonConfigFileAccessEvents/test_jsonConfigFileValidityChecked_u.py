"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileValidityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileValidityChecked
    target = JsonConfigFileTarget()
    mothers = (JsonFileValidityChecked, ConfigFileValidityChecked, JsonConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file validity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file validity checked event",
        "classDescription": "class contained all basic information/functinality of a json config file validity checked event"
    }
