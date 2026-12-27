"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemIdentity
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentIdentity, OperatingSystemMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "operatingSystemMetadataError",
        "event": "failed update operating system identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system identity error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system identity error"
    }
