"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.domicileMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStorageError
    target = DomicileMonitorTarget()
    mothers = (MonitorStorageError, DomicileMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "domicileMonitorStorageError",
        "event": "domicile monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor storage error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor storage error"
    }