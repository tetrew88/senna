"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorDisabled
    target = DomicileMonitorTarget()
    mothers = (MonitorDisabled, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor disabled event"
    }