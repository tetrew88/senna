"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedSaveEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedSaveMonitor, EventMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "eventMonitorStorageError",
        "event": "failed save event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save event monitor error"
    }
