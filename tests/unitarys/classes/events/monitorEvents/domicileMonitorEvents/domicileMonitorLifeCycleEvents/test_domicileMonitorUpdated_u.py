"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorUpdated
    target = DomicileMonitorTarget()
    mothers = (MonitorUpdated, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor updated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor updated event"
    }