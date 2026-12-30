"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorTagsEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorTagsEvent, DomicileMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "domicileMonitorTagsEvent",
        "event": "domicile monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor tags event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor tags event"
    }