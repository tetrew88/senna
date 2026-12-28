"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedCheckSecretKeyFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileConformity
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileConformity, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateError",
        "event": "failed check secret key file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file conformity error"
    }
