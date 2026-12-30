"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorError
    target = DomicileMonitorTarget()
    mothers = (DomicileMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "domicileMonitorError",
        "event": "domicile monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor error",
        "classDescription": "class contained all basic information/functinality of all domicile monitor error of the core"
    }