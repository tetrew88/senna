"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.personPreferenceTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceTagsError
    target = PersonPreferenceTarget()
    mothers = (ClassTagsError, PersonPreferenceError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personPreferenceTagsError",
        "event": "person preference tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference tags error",
        "classDescription": "class contained all basic information/functinality of all person preference tags error of the core"
    }
