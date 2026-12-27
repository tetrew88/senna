"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = JsonConfigFileEqualityChecked
    target = JsonConfigFileTarget()
    acceptedComparedClasses = [JsonFile]
    mothers = (JsonFileEqualityChecked, ConfigFileEqualityChecked, JsonConfigFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonEvent",
        "event": "json config file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file equality checked event",
        "classDescription": "class contained all basic information/functinality of a json config file equality checked event"
    }
