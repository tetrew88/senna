"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_applicationEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ApplicationEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ApplicationEqualityChecked
    target = ApplicationTarget()
    mothers = (ApplicationComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonEvent",
        "event": "application equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application equality checked event",
        "classDescription": "class contained all basic information/functinality of an application equality checked event"
    }
