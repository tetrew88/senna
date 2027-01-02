"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PersonAuthorizationEqualityChecked
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonEvent",
        "event": "person authorization equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization equality checked event",
        "classDescription": "class contained all basic information/functinality of a person authorization equality checked event"
    }
