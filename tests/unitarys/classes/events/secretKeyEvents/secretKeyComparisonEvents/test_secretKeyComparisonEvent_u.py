"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SecretKeyComparisonEvent
    target = SecretKeyTarget()
    mothers = (ClassComparisonEvent, SecretKeyEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonEvent",
        "event": "secret key comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key comparison event",
        "classDescription": "class contained all basic information/functinality of a secret key comparison event"
    }
