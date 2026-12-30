"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorPriorityError
    target = DomicileMonitorTarget()
    mothers = (MonitorPriorityError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile monitor priority error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor priority error"
    }