"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStartDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedStartMonitor, DomicileMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "domicileMonitorOperationError",
        "event": "failed start domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start domicile monitor error"
    }