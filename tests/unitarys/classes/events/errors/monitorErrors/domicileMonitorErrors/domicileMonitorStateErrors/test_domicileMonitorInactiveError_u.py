"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorInactiveError
    target = DomicileMonitorTarget()
    mothers = (MonitorInactiveError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor inactive error"
    }