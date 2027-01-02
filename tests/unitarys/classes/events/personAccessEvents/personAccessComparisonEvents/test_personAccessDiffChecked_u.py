"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PersonAccessDiffChecked
    target = PersonAccessTarget()
    mothers = (PersonAccessComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonEvent",
        "event": "person access diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access diff checked event",
        "classDescription": "class contained all basic information/functinality of a person access diff checked event"
    }
