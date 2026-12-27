"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorTagsErrors.failedAddNetworkMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddNetworkMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddNetworkMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddNetworkMonitorTag
    target = NetworkMonitorTarget()
    mothers = (FailedAddMonitorTag, NetworkMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "networkMonitorTagsError",
        "event": "failed add network monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add network monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add network monitor tag error"
    }
