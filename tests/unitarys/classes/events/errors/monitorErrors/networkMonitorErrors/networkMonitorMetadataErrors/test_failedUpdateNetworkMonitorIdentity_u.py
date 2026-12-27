"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorIdentity
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, NetworkMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "networkMonitorMetadataError",
        "event": "failed update network monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor identity error"
    }
