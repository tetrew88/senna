"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorLockedError
    target = DomicileMonitorTarget()
    mothers = (MonitorLockedError, DomicileMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of domicile monitor locked error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor locked error"
    }