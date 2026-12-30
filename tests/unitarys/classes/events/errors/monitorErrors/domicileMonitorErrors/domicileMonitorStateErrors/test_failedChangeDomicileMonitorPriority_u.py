"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileMonitorPriority
    target = DomicileMonitorTarget()
    mothers = (FailedChangeMonitorPriority, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "domicileMonitorStateError",
        "event": "failed change domicile monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile monitor priority error"
    }