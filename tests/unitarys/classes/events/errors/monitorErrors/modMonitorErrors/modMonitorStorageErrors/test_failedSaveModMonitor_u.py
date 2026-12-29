"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedSaveModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveModMonitor
    target = ModMonitorTarget()
    mothers = (FailedSaveMonitor, ModMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "modMonitorStorageError",
        "event": "failed save mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save mod monitor error"
    }
