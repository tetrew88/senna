"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedInspectDomicileMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectDomicileMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectDomicileMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectDomicileMonitor
    target = DomicileMonitorTarget()
    mothers = (FailedInspectMonitor, DomicileMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "domicileMonitorAccessError",
        "event": "failed inspect domicile monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect domicile monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect domicile monitor error"
    }