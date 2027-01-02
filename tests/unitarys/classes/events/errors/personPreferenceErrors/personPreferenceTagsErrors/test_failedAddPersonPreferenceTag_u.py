"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedAddPersonPreferenceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPersonPreferenceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPersonPreferenceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPersonPreferenceTag
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "personPreferenceTagsError",
        "event": "failed add person preference tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add person preference tag error",
        "classDescription": "class contained all basic information/functinality of a failed add person preference tag error"
    }
