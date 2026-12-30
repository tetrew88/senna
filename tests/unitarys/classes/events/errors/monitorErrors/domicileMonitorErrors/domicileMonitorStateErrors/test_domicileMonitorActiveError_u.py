"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorActiveError
    target = DomicileMonitorTarget()
    mothers = (MonitorActiveError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile monitor active error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor active error"
    }