"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceExtraData
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "personPreferenceMetadataError",
        "event": "failed update person preference extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference extra data error"
    }
