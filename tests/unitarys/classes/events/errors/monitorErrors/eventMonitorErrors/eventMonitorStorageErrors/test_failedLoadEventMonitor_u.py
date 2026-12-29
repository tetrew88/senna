"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedLoadEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedLoadMonitor, EventMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "eventMonitorStorageError",
        "event": "failed load event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load event monitor error"
    }
