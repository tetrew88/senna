"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedUnlockDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedUnlockMonitor, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateError",
        "event": "failed unlock domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock domicile monitor error"
    }