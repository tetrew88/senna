"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStateEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorStateEvent, DomicileMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor state event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor state event"
    }