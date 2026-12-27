"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonFileComparisonEvent
    target = JsonFileTarget()
    mothers = (FileComparisonEvent, JsonFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonEvent",
        "event": "json file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file comparison event",
        "classDescription": "class contained all basic information/functinality of a json file comparison event"
    }
