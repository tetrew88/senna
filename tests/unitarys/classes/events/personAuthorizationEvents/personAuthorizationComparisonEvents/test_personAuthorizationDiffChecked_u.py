"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PersonAuthorizationDiffChecked
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonEvent",
        "event": "person authorization diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization diff checked event",
        "classDescription": "class contained all basic information/functinality of a person authorization diff checked event"
    }
