"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedUpdateNetworkMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkMonitorTags
    target = NetworkMonitorTarget()
    mothers = (FailedUpdateMonitorTags, NetworkMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "networkMonitorTagsError",
        "event": "failed update network monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update network monitor tags error"
    }
