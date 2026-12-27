"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the JsonFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = JsonFileEqualityChecked
    target = JsonFileTarget()
    mothers = (FileEqualityChecked, JsonFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonEvent",
        "event": "json file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file equality checked event",
        "classDescription": "class contained all basic information/functinality of a json file equality checked event"
    }
