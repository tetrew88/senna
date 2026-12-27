"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedRegisterProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedRegisterMonitor, ProcessMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "processMonitorStorageError",
        "event": "failed register process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register process monitor error"
    }
