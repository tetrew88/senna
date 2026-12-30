"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorLifeCycleError
    target = DomicileMonitorTarget()
    mothers = (MonitorLifeCycleError, DomicileMonitorError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "domicile monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor life cycle error"
    }