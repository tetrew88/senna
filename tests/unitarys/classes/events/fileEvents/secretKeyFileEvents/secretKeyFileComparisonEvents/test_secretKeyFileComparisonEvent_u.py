"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SecretKeyFileComparisonEvent
    target = SecretKeyFileTarget()
    mothers = (FileComparisonEvent, SecretKeyFileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonEvent",
        "event": "secret key file comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file comparison event",
        "classDescription": "class contained all basic information/functinality of a secret key file comparison event"
    }
