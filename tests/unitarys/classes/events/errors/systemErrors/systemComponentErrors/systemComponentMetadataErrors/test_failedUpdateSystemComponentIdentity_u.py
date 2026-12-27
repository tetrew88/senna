"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentIdentity
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "systemComponentMetadataError",
        "event": "failed update system component identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component identity error",
        "classDescription": "class contained all basic information/functinality of a failed update system component identity error"
    }
