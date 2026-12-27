"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorDescription
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, NetworkMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "networkMonitorMetadataError",
        "event": "failed update network monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor description error"
    }
