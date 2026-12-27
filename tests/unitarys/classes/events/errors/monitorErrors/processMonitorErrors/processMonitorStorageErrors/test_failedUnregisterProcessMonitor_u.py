"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedUnregisterProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedUnregisterMonitor, ProcessMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "processMonitorStorageError",
        "event": "failed unregister process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister process monitor error"
    }
