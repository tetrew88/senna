"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedUpdateProtocolDeviceTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceTags
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "protocolDeviceTagsError",
        "event": "failed update protocol device tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device tags error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device tags error"
    }