"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedSaveNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedSaveMonitor, NetworkMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkMonitorStorageError",
        "event": "failed save network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save network monitor error"
    }
