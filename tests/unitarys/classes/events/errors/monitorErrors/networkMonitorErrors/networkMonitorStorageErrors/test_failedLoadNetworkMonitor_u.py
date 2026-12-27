"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedLoadNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedLoadMonitor, NetworkMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkMonitorStorageError",
        "event": "failed load network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load network monitor error"
    }
