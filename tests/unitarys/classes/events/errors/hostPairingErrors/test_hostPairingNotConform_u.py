"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingNotConform
    target = HostPairingTarget()
    mothers = (ClassNotConform, HostPairingError)
    defaultValues = {
        "eventType": "hostPairingError",
        "event": "host pairing not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of host pairing not conform error",
        "classDescription": "class contained all basic information/functinality of a host pairing not conform error"
    }
