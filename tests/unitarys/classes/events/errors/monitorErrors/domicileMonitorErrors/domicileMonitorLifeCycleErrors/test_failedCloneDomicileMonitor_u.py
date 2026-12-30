"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCloneDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedCloneMonitor, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed clone domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone domicile monitor error"
    }