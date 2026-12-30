"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStopDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedStopMonitor, DomicileMonitorOperationError)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "domicileMonitorOperationError",
        "event": "failed stop domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed stop domicile monitor error"
    }