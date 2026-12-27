"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_configFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ConfigFileComparisonEvent
    target = ConfigFileTarget()
    mothers = (FileComparisonEvent, ConfigFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonEvent",
        "event": "config file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file comparison event",
        "classDescription": "class contained all basic information/functinality of a config file comparison event"
    }
