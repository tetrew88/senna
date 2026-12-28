"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyAccessError
    target = SecretKeyTarget()
    mothers = (ClassAccessError, SecretKeyError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyAccessError",
        "event": "secret key access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key access error",
        "classDescription": "class contained all basic information/functinality of all secret key access error of the core"
    }
