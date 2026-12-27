"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedLoadSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedLoadMonitor, SystemMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemMonitorStorageError",
        "event": "failed load system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load system monitor error"
    }
