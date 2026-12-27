"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedSaveSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedSaveMonitor, SystemMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemMonitorStorageError",
        "event": "failed save system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save system monitor error"
    }
