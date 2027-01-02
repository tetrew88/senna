"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.personPreferenceMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceMetadataError
    target = PersonPreferenceTarget()
    mothers = (ClassMetadataError, PersonPreferenceError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personPreferenceMetadataError",
        "event": "person preference metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference metadata error",
        "classDescription": "class contained all basic information/functinality of all person preference metadata error of the core"
    }
