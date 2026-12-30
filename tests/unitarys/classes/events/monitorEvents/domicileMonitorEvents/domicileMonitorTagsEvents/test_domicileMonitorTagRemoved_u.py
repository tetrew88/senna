"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTagRemoved
    target = DomicileMonitorTarget()
    mothers = (MonitorTagRemoved, DomicileMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "domicileMonitorTagsEvent",
        "event": "domicile monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor tag removed event"
    }