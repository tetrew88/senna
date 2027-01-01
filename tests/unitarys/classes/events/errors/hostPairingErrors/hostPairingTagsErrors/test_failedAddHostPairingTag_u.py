"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedAddHostPairingTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHostPairingTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHostPairingTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHostPairingTag
    target = HostPairingTarget()
    mothers = (HostPairingTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "hostPairingTagsError",
        "event": "failed add host pairing tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add host pairing tag error",
        "classDescription": "class contained all basic information/functinality of a failed add host pairing tag error"
    }
