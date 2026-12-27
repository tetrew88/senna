"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedAddClassTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddClassTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddClassTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddClassTag
    target = MainClassTarget()
    mothers = (ClassTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "classTagsError",
        "event": "failed add class tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add class tag error",
        "classDescription": "class contained all basic information/functinality of a failed add class tag error"
    }
