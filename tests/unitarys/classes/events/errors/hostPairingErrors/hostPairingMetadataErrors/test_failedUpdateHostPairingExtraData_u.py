"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingExtraData
    target = HostPairingTarget()
    mothers = (HostPairingMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "hostPairingMetadataError",
        "event": "failed update host pairing extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing extra data error"
    }
