"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedRemovePersonPreferenceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePersonPreferenceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePersonPreferenceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePersonPreferenceTag
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "personPreferenceTagsError",
        "event": "failed remove person preference tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove person preference tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove person preference tag error"
    }
