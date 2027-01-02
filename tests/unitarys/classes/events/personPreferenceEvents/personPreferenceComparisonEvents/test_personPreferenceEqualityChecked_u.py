"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PersonPreferenceEqualityChecked
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonEvent",
        "event": "person preference equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference equality checked event",
        "classDescription": "class contained all basic information/functinality of a person preference equality checked event"
    }
