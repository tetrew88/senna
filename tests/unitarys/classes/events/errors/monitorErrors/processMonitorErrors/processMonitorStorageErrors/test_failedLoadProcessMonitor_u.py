"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedLoadProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedLoadMonitor, ProcessMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "processMonitorStorageError",
        "event": "failed load process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load process monitor error"
    }
