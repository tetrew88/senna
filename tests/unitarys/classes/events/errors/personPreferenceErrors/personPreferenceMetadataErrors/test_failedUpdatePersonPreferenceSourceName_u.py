"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceSourceName
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "personPreferenceMetadataError",
        "event": "failed update person preference source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference source name error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference source name error"
    }
