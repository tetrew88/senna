"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedUpdateProtocolTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolTags
    target = ProtocolTarget()
    mothers = (ProtocolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "protocolTagsError",
        "event": "failed update protocol tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol tags error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol tags error"
    }