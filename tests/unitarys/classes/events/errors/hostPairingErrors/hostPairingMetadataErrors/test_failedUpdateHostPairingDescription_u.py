"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingDescription
    target = HostPairingTarget()
    mothers = (HostPairingMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "hostPairingMetadataError",
        "event": "failed update host pairing description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing description error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing description error"
    }
