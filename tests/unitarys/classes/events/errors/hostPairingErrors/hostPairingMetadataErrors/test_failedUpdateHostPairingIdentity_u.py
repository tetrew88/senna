"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingIdentity
    target = HostPairingTarget()
    mothers = (HostPairingMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "hostPairingMetadataError",
        "event": "failed update host pairing identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing identity error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing identity error"
    }
