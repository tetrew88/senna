"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedRemovePersonAuthorizationTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePersonAuthorizationTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePersonAuthorizationTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePersonAuthorizationTag
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "personAuthorizationTagsError",
        "event": "failed remove person authorization tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove person authorization tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove person authorization tag error"
    }
