"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.hostPairingMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingMetadataError
    target = HostPairingTarget()
    mothers = (ClassMetadataError, HostPairingError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "hostPairingMetadataError",
        "event": "host pairing metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host pairing metadata error",
        "classDescription": "class contained all basic information/functinality of all host pairing metadata error of the core"
    }
