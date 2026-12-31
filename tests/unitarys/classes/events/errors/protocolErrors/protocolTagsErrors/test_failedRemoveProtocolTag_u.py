"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedRemoveProtocolTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProtocolTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProtocolTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProtocolTag
    target = ProtocolTarget()
    mothers = (ProtocolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "protocolTagsError",
        "event": "failed remove protocol tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove protocol tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove protocol tag error"
    }