"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.hostPairingTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTagsError
    target = HostPairingTarget()
    mothers = (ClassTagsError, HostPairingError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "hostPairingTagsError",
        "event": "host pairing tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing tags error",
        "classDescription": "class contained all basic information/functinality of all host pairing tags error of the core"
    }
