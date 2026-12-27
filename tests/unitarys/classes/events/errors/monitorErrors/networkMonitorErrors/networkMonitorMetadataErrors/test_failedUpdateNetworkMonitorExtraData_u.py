"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorExtraData
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, NetworkMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "networkMonitorMetadataError",
        "event": "failed update network monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor extra data error"
    }
