"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedRegisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedRegisterMonitor, DomicileMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "domicileMonitorStorageError",
        "event": "failed register domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register domicile monitor error"
    }