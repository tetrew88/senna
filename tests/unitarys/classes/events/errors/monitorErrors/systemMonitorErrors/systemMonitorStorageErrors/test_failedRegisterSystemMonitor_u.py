"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStorageErrors.failedRegisterSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedRegisterMonitor, SystemMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemMonitorStorageError",
        "event": "failed register system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register system monitor error"
    }
