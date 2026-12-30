"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStateEvents.domicileMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorConformityChecked
    target = DomicileMonitorTarget()
    mothers = (MonitorConformityChecked, DomicileMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileMonitorStateEvent",
        "event": "domicile monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor conformity checked event"
    }