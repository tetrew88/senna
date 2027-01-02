"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedRemovePersonAccessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemovePersonAccessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemovePersonAccessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemovePersonAccessTag
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "personAccessTagsError",
        "event": "failed remove person access tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove person access tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove person access tag error"
    }
