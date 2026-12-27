"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedUnregisterSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedUnregisterMonitor, SystemMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemMonitorStorageError",
        "event": "failed unregister system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister system monitor error"
    }
