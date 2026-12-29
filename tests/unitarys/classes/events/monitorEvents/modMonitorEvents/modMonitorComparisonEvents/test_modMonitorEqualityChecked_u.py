"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_modMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ModMonitorEqualityChecked
    target = ModMonitorTarget()
    mothers = (MonitorEqualityChecked, ModMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonEvent",
        "event": "mod monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a mod monitor equality checked event"
    }
