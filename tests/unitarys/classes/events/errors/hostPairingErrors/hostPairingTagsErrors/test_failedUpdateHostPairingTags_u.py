"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedUpdateHostPairingTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingTags
    target = HostPairingTarget()
    mothers = (HostPairingTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "hostPairingTagsError",
        "event": "failed update host pairing tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing tags error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing tags error"
    }
