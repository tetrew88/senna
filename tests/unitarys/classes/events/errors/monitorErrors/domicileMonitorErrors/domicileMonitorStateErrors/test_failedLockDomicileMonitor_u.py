"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedLockDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedLockMonitor, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateError",
        "event": "failed lock domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock domicile monitor error"
    }