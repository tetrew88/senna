"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedDisableDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedDisableMonitor, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateError",
        "event": "failed disable domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable domicile monitor error"
    }