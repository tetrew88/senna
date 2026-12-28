"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileComparisonEvents.secretKeyFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SecretKeyFileDiffChecked
    target = SecretKeyFileTarget()
    mothers = (FileDiffChecked, SecretKeyFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonEvent",
        "event": "secret key file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file diff checked event",
        "classDescription": "class contained all basic information/functinality of a secret key file diff checked event"
    }
