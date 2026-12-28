"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyComparisonEvents.secretKeyDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SecretKeyDiffChecked
    target = SecretKeyTarget()
    mothers = (SecretKeyComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonEvent",
        "event": "secret key diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key diff checked event",
        "classDescription": "class contained all basic information/functinality of a secret key diff checked event"
    }
