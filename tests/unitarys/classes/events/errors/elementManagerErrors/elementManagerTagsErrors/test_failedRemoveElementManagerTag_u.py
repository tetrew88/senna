"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedRemoveElementManagerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveElementManagerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveElementManagerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveElementManagerTag
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "elementManagerTagsError",
        "event": "failed remove element manager tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove element manager tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove element manager tag error"
    }