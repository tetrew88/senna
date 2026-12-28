"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyExtraData
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "secretKeyMetadataError",
        "event": "failed update secret key extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key extra data error"
    }
