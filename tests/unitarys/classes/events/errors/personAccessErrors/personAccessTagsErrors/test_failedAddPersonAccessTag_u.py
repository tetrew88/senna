"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.failedAddPersonAccessTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddPersonAccessTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddPersonAccessTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddPersonAccessTag
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "personAccessTagsError",
        "event": "failed add person access tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add person access tag error",
        "classDescription": "class contained all basic information/functinality of a failed add person access tag error"
    }
