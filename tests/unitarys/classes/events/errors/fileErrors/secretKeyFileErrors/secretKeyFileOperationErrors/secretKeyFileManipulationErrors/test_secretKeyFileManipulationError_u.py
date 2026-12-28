"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.secretKeyFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileManipulationError
    target = SecretKeyFileTarget()
    mothers = (FileManipulationError, SecretKeyFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "secretKeyFileManipulationError",
        "event": "secret key file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file manipulation error",
        "classDescription": "class contained all basic information/functinality of all secret key file manipulation error of the core"
    }
