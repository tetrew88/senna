"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedUnregisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedUnregisterMonitor, NetworkMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkMonitorStorageError",
        "event": "failed unregister network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister network monitor error"
    }
