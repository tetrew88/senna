"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.networkMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorTagsError
    target = NetworkMonitorTarget()
    mothers = (MonitorTagsError, NetworkMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkMonitorTagsError",
        "event": "network monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor tags error",
        "classDescription": "class contained all basic information/functinality of a network monitor tags error"
    }
