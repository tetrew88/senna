"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSecretKeyFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSecretKeyFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSecretKeyFileState
    target = SecretKeyFileTarget()
    mothers = (FailedChangeFileState, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyFileStateError",
        "event": "failed change secret key file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change secret key file state error",
        "classDescription": "class contained all basic information/functinality of a failed change secret key file state error"
    }
