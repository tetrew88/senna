"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostPairingSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostPairingSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostPairingSourceName
    target = HostPairingTarget()
    mothers = (HostPairingMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "hostPairingMetadataError",
        "event": "failed update host pairing source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host pairing source name error",
        "classDescription": "class contained all basic information/functinality of a failed update host pairing source name error"
    }
