"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedRemovePersonTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePersonTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePersonTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePersonTag
    target = PersonTarget()
    mothers = (PersonTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "personTagsError",
        "event": "failed remove person tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove person tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove person tag error"
    }
