"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFilePath
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFilePath, SecretKeyFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "secretKeyFileMetadataError",
        "event": "failed update secret key file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file path error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file path error"
    }
