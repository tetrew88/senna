"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedSaveProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedSaveMonitor, ProcessMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processMonitorStorageError",
        "event": "failed save process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save process monitor error"
    }
