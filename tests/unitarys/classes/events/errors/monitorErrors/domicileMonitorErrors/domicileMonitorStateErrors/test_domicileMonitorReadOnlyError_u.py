"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorReadOnlyError
    target = DomicileMonitorTarget()
    mothers = (MonitorReadOnlyError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile monitor read only error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor read only error"
    }