"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeySourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeySourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeySourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeySourceName
    target = SecretKeyTarget()
    mothers = (SecretKeyMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "secretKeyMetadataError",
        "event": "failed update secret key source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key source name error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key source name error"
    }
