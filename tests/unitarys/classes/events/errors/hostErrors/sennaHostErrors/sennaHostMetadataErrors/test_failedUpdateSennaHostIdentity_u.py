"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostIdentity
    target = SennaHostTarget()
    mothers = (FailedUpdateHostIdentity, SennaHostMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "sennaHostMetadataError",
        "event": "failed update senna host identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host identity error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host identity error"
    }
