"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedCheckDomiciles import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckDomiciles_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomiciles

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckDomiciles
    target = DomicileMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, DomicileMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "domicileMonitorOperationError",
        "event": "failed check domiciles",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domiciles error",
        "classDescription": "class contained all basic information/functinality of a failed check domiciles error"
    }