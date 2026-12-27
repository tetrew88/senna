"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedRemoveSystemComponentTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSystemComponentTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSystemComponentTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSystemComponentTag
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "systemComponentTagsError",
        "event": "failed remove system component tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove system component tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove system component tag error"
    }
