"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonAuthorizationComparisonEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassComparisonEvent, PersonAuthorizationEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonEvent",
        "event": "person authorization comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization comparison event",
        "classDescription": "class contained all basic information/functinality of a person authorization comparison event"
    }
