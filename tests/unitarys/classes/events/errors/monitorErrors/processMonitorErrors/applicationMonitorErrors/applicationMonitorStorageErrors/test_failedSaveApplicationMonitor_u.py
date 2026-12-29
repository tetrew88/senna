"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedSaveApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedSaveProcessMonitor, ApplicationMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "applicationMonitorStorageError",
        "event": "failed save application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save application monitor error"
    }
