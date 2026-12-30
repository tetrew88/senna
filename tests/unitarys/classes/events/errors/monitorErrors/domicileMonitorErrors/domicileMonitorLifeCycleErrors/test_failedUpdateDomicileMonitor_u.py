"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitor, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed update domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor error"
    }