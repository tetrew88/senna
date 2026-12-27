"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedRemoveSystemTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSystemTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSystemTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSystemTag
    target = SystemTarget()
    mothers = (SystemTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "systemTagsError",
        "event": "failed remove system tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove system tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove system tag error"
    }
