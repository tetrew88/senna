"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedAddProtocolTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProtocolTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProtocolTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProtocolTag
    target = ProtocolTarget()
    mothers = (ProtocolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "protocolTagsError",
        "event": "failed add protocol tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add protocol tag error",
        "classDescription": "class contained all basic information/functinality of a failed add protocol tag error"
    }