"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedAddElementManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddElementManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddElementManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddElementManagerTag
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "elementManagerTagsError",
        "event": "failed add element manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add element manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed add element manager tag error"
    }