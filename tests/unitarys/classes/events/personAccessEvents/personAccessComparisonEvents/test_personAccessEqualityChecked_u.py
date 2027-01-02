"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PersonAccessEqualityChecked
    target = PersonAccessTarget()
    mothers = (PersonAccessComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonEvent",
        "event": "person access equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access equality checked event",
        "classDescription": "class contained all basic information/functinality of a person access equality checked event"
    }
