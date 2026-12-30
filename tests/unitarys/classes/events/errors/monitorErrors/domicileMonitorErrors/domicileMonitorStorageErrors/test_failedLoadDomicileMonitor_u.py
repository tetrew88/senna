"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedLoadDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedLoadMonitor, DomicileMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "domicileMonitorStorageError",
        "event": "failed load domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load domicile monitor error"
    }