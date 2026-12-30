"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorLocked
    target = DomicileMonitorTarget()
    mothers = (MonitorLocked, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor locked event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor locked event"
    }