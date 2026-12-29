"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedUnregisterModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterModMonitor
    target = ModMonitorTarget()
    mothers = (FailedUnregisterMonitor, ModMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "modMonitorStorageError",
        "event": "failed unregister mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister mod monitor error"
    }
