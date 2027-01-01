"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingAttributeNotConform
    target = HostPairingTarget()
    mothers = (ClassAttributeNotConform, HostPairingError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "hostPairingError",
        "event": "host pairing attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of host pairing attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a host pairing attribute not conform error"
    }
