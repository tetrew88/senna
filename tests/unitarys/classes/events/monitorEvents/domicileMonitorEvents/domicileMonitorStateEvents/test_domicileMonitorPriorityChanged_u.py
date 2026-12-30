"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorPriorityChanged
    target = DomicileMonitorTarget()
    mothers = (MonitorPriorityChanged, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor priority changed event"
    }