"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedUpdateElementManagerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerTags
    target = ElementManagerTarget()
    mothers = (ElementManagerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "elementManagerTagsError",
        "event": "failed update element manager tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager tags error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager tags error"
    }