"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileCompletenessChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileCompletenessChecked
    target = JsonConfigFileTarget()
    mothers = (ConfigFileCompletenessChecked, JsonConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileAccessEvent",
        "event": "json config file completeness checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file completeness checked event",
        "classDescription": "class contained all basic information/functinality of a json config file completeness checked event"
    }
