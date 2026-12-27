"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_configFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ConfigFileEqualityChecked
    target = ConfigFileTarget()
    mothers = (FileEqualityChecked, ConfigFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonEvent",
        "event": "config file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file equality checked event",
        "classDescription": "class contained all basic information/functinality of a config file equality checked event"
    }
