"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.modMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStorageError
    target = ModMonitorTarget()
    mothers = (MonitorStorageError, ModMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "modMonitorStorageError",
        "event": "mod monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor storage error",
        "classDescription": "class contained all basic information/functinality of a mod monitor storage error"
    }
