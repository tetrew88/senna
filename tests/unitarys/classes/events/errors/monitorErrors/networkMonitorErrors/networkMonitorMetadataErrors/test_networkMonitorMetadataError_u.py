"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.networkMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorMetadataError
    target = NetworkMonitorTarget()
    mothers = (MonitorMetadataError, NetworkMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkMonitorMetadataError",
        "event": "network monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a network monitor metadata error"
    }
