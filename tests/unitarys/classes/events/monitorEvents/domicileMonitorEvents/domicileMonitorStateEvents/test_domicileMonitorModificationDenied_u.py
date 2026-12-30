"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorModificationDenied
    target = DomicileMonitorTarget()
    mothers = (MonitorModificationDenied, DomicileMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of domicile monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor modification denied event"
    }