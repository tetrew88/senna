"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedRemoveProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProtocolDeviceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProtocolDeviceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProtocolDeviceTag
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "protocolDeviceTagsError",
        "event": "failed remove protocol device tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove protocol device tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove protocol device tag error"
    }