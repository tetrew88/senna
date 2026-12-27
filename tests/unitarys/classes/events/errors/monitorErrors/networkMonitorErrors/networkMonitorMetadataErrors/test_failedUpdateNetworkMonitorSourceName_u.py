"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.failedUpdateNetworkMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorSourceName
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, NetworkMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "networkMonitorMetadataError",
        "event": "failed update network monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor source name error"
    }
