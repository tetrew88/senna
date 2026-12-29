"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedUnregisterEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedUnregisterMonitor, EventMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "eventMonitorStorageError",
        "event": "failed unregister event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister event monitor error"
    }
