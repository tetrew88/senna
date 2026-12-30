"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorExpiredError
    target = DomicileMonitorTarget()
    mothers = (MonitorExpiredError, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "domicile monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of domicile monitor expired error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor expired error"
    }