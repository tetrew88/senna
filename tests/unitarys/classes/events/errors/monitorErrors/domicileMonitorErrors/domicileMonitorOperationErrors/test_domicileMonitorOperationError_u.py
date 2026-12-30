"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.domicileMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorOperationError
    target = DomicileMonitorTarget()
    mothers = (MonitorOperationError, DomicileMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "domicileMonitorOperationError",
        "event": "domicile monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor operation error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor operation error"
    }