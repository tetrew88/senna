"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedActivateDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedActivateMonitor, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateError",
        "event": "failed activate domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate domicile monitor error"
    }