"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorComparisonEvents.applicationMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ApplicationMonitorEqualityChecked
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorEqualityChecked, ApplicationMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonEvent",
        "event": "application monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of an application monitor equality checked event"
    }
