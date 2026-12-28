"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedInspectSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "secretKeyAccessError",
        "event": "failed inspect secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect secret key error",
        "classDescription": "class contained all basic information/functinality of a failed inspect secret key error"
    }
