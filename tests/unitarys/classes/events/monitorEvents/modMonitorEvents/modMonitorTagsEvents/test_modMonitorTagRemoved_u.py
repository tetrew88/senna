"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTagRemoved
    target = ModMonitorTarget()
    mothers = (MonitorTagRemoved, ModMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "modMonitorTagsEvent",
        "event": "mod monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a mod monitor tag removed event"
    }
