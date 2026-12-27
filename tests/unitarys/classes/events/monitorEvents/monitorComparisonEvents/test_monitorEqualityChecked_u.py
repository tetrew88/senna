"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_monitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the MonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = MonitorEqualityChecked
    target = MonitorTarget()
    mothers = (MonitorComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "monitorComparisonEvent",
        "event": "monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a monitor equality checked event"
    }
