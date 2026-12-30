"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStateError
    target = DomicileMonitorTarget()
    mothers = (MonitorStateError, DomicileMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileMonitorStateError",
        "event": "domicile monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor state error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor state error"
    }