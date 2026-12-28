"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyDescription
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "secretKeyMetadataError",
        "event": "failed update secret key description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key description error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key description error"
    }
