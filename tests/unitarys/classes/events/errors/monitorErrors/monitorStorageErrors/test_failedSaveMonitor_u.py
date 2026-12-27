"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedSaveMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveMonitor
    target = MonitorTarget()
    mothers = (MonitorStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "monitorStorageError",
        "event": "failed save monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save monitor error"
    }
