"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessIdentity
    target = ProcessTarget()
    mothers = (ProcessMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "processMetadataError",
        "event": "failed update process identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process identity error",
        "classDescription": "class contained all basic information/functinality of a failed update process identity error"
    }
