"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.secretKeyFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileMetadataError
    target = SecretKeyFileTarget()
    mothers = (FileMetadataError, SecretKeyFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "secretKeyFileMetadataError",
        "event": "secret key file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file metadata error",
        "classDescription": "class contained all basic information/functinality of all secret key file metadata error of the core"
    }
