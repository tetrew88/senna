"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedRemoveNetworkMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveNetworkMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveNetworkMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveNetworkMonitorTag
    target = NetworkMonitorTarget()
    mothers = (FailedRemoveMonitorTag, NetworkMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "networkMonitorTagsError",
        "event": "failed remove network monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove network monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove network monitor tag error"
    }
