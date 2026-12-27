"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.systemMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStorageError
    target = SystemMonitorTarget()
    mothers = (MonitorStorageError, SystemMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemMonitorStorageError",
        "event": "system monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor storage error",
        "classDescription": "class contained all basic information/functinality of a system monitor storage error"
    }
