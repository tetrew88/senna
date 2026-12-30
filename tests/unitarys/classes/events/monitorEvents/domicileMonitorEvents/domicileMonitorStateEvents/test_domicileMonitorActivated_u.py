"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorActivated
    target = DomicileMonitorTarget()
    mothers = (MonitorActivated, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor activated event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor activated event"
    }