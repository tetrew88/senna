"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedUpdatePersonPreferenceTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceTags
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "personPreferenceTagsError",
        "event": "failed update person preference tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference tags error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference tags error"
    }
