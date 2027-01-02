"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedUpdatePersonAccessTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessTags
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "personAccessTagsError",
        "event": "failed update person access tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access tags error",
        "classDescription": "class contained all basic information/functinality of a failed update person access tags error"
    }
