"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedUpdateHostTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostTags
    target = HostTarget()
    mothers = (HostTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "hostTagsError",
        "event": "failed update host tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host tags error",
        "classDescription": "class contained all basic information/functinality of a failed update host tags error"
    }
