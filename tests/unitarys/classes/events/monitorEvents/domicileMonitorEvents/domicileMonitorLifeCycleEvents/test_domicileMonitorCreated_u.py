"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorCreated
    target = DomicileMonitorTarget()
    mothers = (MonitorCreated, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor created event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor created event"
    }