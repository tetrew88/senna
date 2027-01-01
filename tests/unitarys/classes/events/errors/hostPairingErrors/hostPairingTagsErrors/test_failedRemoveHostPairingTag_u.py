"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedRemoveHostPairingTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHostPairingTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHostPairingTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHostPairingTag
    target = HostPairingTarget()
    mothers = (HostPairingTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "hostPairingTagsError",
        "event": "failed remove host pairing tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove host pairing tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove host pairing tag error"
    }
