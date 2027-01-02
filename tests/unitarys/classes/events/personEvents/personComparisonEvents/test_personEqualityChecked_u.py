"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PersonEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PersonEqualityChecked
    target = PersonTarget()
    mothers = (PersonComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonEvent",
        "event": "person equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person equality checked event",
        "classDescription": "class contained all basic information/functinality of a person equality checked event"
    }
