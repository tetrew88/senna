"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_configFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ConfigFileDiffChecked
    target = ConfigFileTarget()
    mothers = (FileDiffChecked, ConfigFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonEvent",
        "event": "config file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file diff checked event",
        "classDescription": "class contained all basic information/functinality of a config file diff checked event"
    }
