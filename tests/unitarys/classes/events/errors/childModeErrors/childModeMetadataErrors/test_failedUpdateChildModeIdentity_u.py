"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeIdentity
    target = ChildModeTarget()
    mothers = (ChildModeMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "childModeMetadataError",
        "event": "failed update child mode identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode identity error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode identity error"
    }
