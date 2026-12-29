"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedRegisterModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterModMonitor
    target = ModMonitorTarget()
    mothers = (FailedRegisterMonitor, ModMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "modMonitorStorageError",
        "event": "failed register mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register mod monitor error"
    }
