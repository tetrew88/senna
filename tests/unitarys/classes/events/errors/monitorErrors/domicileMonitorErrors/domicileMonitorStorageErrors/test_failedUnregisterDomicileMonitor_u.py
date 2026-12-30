"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedUnregisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedUnregisterMonitor, DomicileMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "domicileMonitorStorageError",
        "event": "failed unregister domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister domicile monitor error"
    }