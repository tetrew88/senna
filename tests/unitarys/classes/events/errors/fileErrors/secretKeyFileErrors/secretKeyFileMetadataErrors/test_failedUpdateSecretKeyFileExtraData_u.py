"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileExtraData
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileExtraData, SecretKeyFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "secretKeyFileMetadataError",
        "event": "failed update secret key file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file extra data error"
    }
