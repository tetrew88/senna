"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorUnlockedError
    target = DomicileMonitorTarget()
    mothers = (MonitorUnlockedError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor unlocked error"
    }