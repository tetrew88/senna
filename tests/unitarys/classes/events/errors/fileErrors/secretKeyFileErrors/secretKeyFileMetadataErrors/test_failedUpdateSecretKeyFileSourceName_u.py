"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileSourceName
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileSourceName, SecretKeyFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "secretKeyFileMetadataError",
        "event": "failed update secret key file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file source name error"
    }
