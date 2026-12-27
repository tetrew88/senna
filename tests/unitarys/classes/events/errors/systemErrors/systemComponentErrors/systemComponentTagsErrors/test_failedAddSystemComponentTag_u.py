"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSystemComponentTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSystemComponentTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSystemComponentTag
    target = SystemComponentTarget()
    mothers = (SystemComponentTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "systemComponentTagsError",
        "event": "failed add system component tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add system component tag error",
        "classDescription": "class contained all basic information/functinality of a failed add system component tag error"
    }
