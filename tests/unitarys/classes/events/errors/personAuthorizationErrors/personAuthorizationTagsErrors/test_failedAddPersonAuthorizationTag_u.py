"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedAddPersonAuthorizationTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPersonAuthorizationTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPersonAuthorizationTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPersonAuthorizationTag
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "personAuthorizationTagsError",
        "event": "failed add person authorization tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add person authorization tag error",
        "classDescription": "class contained all basic information/functinality of a failed add person authorization tag error"
    }
