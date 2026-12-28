"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedCheckSecretKeyConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyConformity
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateError",
        "event": "failed check secret key conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key conformity error"
    }
