"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedLoadModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadModMonitor
    target = ModMonitorTarget()
    mothers = (FailedLoadMonitor, ModMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "modMonitorStorageError",
        "event": "failed load mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load mod monitor error"
    }
