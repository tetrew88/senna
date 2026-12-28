"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessIdentity
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessIdentity, SennaProcessMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "sennaProcessMetadataError",
        "event": "failed update senna process identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process identity error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process identity error"
    }
