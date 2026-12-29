"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedLoadApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedLoadProcessMonitor, ApplicationMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "applicationMonitorStorageError",
        "event": "failed load application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load application monitor error"
    }
