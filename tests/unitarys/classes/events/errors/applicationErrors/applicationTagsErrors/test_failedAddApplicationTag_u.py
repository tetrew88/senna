"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedAddApplicationTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddApplicationTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddApplicationTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddApplicationTag
    target = ApplicationTarget()
    mothers = (ApplicationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "applicationTagsError",
        "event": "failed add application tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add application tag error",
        "classDescription": "class contained all basic information/functinality of a failed add application tag error"
    }
