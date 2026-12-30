"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorUnlocked
    target = DomicileMonitorTarget()
    mothers = (MonitorUnlocked, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor unlocked event"
    }