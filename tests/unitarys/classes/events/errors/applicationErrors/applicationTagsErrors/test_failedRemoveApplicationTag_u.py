"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedRemoveApplicationTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveApplicationTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveApplicationTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveApplicationTag
    target = ApplicationTarget()
    mothers = (ApplicationTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "applicationTagsError",
        "event": "failed remove application tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove application tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove application tag error"
    }
