"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileDescription
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileDescription, SecretKeyFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "secretKeyFileMetadataError",
        "event": "failed update secret key file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file description error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file description error"
    }
