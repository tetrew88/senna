"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.secretKeyFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileInformationError
    target = SecretKeyFileTarget()
    mothers = (FileInformationError, SecretKeyFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "secret key file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file information error",
        "classDescription": "class contained all basic information/functinality of a secret key file information error"
    }
