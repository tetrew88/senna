"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyIdentity
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "secretKeyMetadataError",
        "event": "failed update secret key identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key identity error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key identity error"
    }
