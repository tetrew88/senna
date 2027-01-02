"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedAddPersonTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPersonTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPersonTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPersonTag
    target = PersonTarget()
    mothers = (PersonTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "personTagsError",
        "event": "failed add person tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add person tag error",
        "classDescription": "class contained all basic information/functinality of a failed add person tag error"
    }
