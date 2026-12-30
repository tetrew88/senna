"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedSaveDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedSaveMonitor, DomicileMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "domicileMonitorStorageError",
        "event": "failed save domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save domicile monitor error"
    }