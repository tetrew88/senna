"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTagAdded
    target = ModMonitorTarget()
    mothers = (MonitorTagAdded, ModMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "modMonitorTagsEvent",
        "event": "mod monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a mod monitor tag added event"
    }
