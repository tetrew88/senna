"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceIdentity
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "personPreferenceMetadataError",
        "event": "failed update person preference identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference identity error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference identity error"
    }
