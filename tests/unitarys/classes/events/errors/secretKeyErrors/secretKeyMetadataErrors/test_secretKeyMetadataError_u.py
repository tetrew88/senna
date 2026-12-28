"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.secretKeyMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyMetadataError
    target = SecretKeyTarget()
    mothers = (ClassMetadataError, SecretKeyError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "secretKeyMetadataError",
        "event": "secret key metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key metadata error",
        "classDescription": "class contained all basic information/functinality of all secret key metadata error of the core"
    }
