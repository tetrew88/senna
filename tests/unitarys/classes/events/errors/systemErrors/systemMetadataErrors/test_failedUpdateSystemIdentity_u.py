"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemIdentity
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "failed update system identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system identity error",
        "classDescription": "class contained all basic information/functinality of a failed update system identity error"
    }
