"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedAddHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHostTag
    target = HostTarget()
    mothers = (HostTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "hostTagsError",
        "event": "failed add host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add host tag error",
        "classDescription": "class contained all basic information/functinality of a failed add host tag error"
    }
