"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedRemoveHostTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHostTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHostTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHostTag
    target = HostTarget()
    mothers = (HostTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "hostTagsError",
        "event": "failed remove host tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove host tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove host tag error"
    }
