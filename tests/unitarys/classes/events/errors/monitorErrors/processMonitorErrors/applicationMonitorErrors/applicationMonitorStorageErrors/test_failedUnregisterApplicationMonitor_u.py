"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedUnregisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedUnregisterProcessMonitor, ApplicationMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "applicationMonitorStorageError",
        "event": "failed unregister application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister application monitor error"
    }
