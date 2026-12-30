"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedInitializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedInitializeMonitor, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed initialize domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize domicile monitor error"
    }