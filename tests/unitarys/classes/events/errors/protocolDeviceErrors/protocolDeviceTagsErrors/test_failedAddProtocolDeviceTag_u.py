"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedAddProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProtocolDeviceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProtocolDeviceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProtocolDeviceTag
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "protocolDeviceTagsError",
        "event": "failed add protocol device tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add protocol device tag error",
        "classDescription": "class contained all basic information/functinality of a failed add protocol device tag error"
    }