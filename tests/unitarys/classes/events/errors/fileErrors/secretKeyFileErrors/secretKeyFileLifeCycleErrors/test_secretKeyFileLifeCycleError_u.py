"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileLifeCycleError
    target = SecretKeyFileTarget()
    mothers = (FileLifeCycleError, SecretKeyFileError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "secret key file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file life cycle error",
        "classDescription": "class contained all basic information/functinality of all secret key file life cycle error of the core"
    }
