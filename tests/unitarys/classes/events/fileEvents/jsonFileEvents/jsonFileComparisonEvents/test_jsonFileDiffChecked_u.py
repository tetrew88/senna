"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the JsonFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = JsonFileDiffChecked
    target = JsonFileTarget()
    mothers = (FileDiffChecked, JsonFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonEvent",
        "event": "json file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file diff checked event",
        "classDescription": "class contained all basic information/functinality of a json file diff checked event"
    }
