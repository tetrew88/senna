"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedRegisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedRegisterMonitor, NetworkMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkMonitorStorageError",
        "event": "failed register network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register network monitor error"
    }
