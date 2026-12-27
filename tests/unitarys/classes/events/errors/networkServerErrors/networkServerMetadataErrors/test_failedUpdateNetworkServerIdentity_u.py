"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerIdentity
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "networkServerMetadataError",
        "event": "failed update network server identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server identity error",
        "classDescription": "class contained all basic information/functinality of a failed update network server identity error"
    }
