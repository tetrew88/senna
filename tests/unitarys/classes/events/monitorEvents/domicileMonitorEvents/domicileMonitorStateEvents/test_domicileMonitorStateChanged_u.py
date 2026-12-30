"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStateChanged
    target = DomicileMonitorTarget()
    mothers = (MonitorStateChanged, DomicileMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor state changed event"
    }