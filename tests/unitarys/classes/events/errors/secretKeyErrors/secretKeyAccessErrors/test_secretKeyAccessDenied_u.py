"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyAccessDenied
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyAccessError",
        "event": "secret key access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of secret key access denied error",
        "classDescription": "class contained all basic information/functinality of a secret key access denied error"
    }
