"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SecretKeyEqualityChecked
    target = SecretKeyTarget()
    mothers = (SecretKeyComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonEvent",
        "event": "secret key equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key equality checked event",
        "classDescription": "class contained all basic information/functinality of a secret key equality checked event"
    }
