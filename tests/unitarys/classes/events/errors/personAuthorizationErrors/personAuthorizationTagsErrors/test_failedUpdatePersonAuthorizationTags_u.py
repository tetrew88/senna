"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedUpdatePersonAuthorizationTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorizationTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorizationTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorizationTags
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "personAuthorizationTagsError",
        "event": "failed update person authorization tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization tags error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization tags error"
    }
