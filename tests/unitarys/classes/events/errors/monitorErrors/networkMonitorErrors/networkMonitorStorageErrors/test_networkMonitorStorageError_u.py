"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.networkMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorStorageError
    target = NetworkMonitorTarget()
    mothers = (MonitorStorageError, NetworkMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkMonitorStorageError",
        "event": "network monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor storage error",
        "classDescription": "class contained all basic information/functinality of a network monitor storage error"
    }
