"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceDescription
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "personPreferenceMetadataError",
        "event": "failed update person preference description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference description error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference description error"
    }
