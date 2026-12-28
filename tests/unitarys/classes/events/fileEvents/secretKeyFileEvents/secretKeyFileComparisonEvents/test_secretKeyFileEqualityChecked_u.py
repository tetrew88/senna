"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = SecretKeyFileEqualityChecked
    target = SecretKeyFileTarget()
    mothers = (FileEqualityChecked, SecretKeyFileComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonEvent",
        "event": "secret key file equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file equality checked event",
        "classDescription": "class contained all basic information/functinality of a secret key file equality checked event"
    }
