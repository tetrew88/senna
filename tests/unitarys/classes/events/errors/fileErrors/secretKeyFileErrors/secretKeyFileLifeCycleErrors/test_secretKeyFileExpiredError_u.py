"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileExpiredError
    target = SecretKeyFileTarget()
    mothers = (FileExpiredError, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "secret key file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of secret key file expired error",
        "classDescription": "class contained all basic information/functinality of a secret key file expired error"
    }
