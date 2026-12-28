"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileIdentity
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileIdentity, SecretKeyFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "secretKeyFileMetadataError",
        "event": "failed update secret key file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file identity error"
    }
