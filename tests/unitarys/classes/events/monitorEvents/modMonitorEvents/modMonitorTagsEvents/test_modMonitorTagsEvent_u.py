"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTagsEvent
    target = ModMonitorTarget()
    mothers = (MonitorTagsEvent, ModMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "modMonitorTagsEvent",
        "event": "mod monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor tags event",
        "classDescription": "class contained all basic information/functinality of a mod monitor tags event"
    }
