"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonConfigFileComparisonEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileComparisonEvent, ConfigFileComparisonEvent, JsonConfigFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonEvent",
        "event": "json config file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file comparison event",
        "classDescription": "class contained all basic information/functinality of a json config file comparison event"
    }
