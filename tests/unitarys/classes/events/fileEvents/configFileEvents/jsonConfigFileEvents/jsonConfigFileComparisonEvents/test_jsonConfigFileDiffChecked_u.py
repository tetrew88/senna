"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = JsonConfigFileDiffChecked
    target = JsonConfigFileTarget()
    mothers = (JsonFileDiffChecked, ConfigFileDiffChecked, JsonConfigFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonEvent",
        "event": "json config file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file diff checked event",
        "classDescription": "class contained all basic information/functinality of a json config file diff checked event"
    }
