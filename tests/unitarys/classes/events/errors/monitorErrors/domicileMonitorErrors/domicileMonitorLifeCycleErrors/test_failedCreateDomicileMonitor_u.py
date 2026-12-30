"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCreateDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedCreateMonitor, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed create domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create domicile monitor error"
    }