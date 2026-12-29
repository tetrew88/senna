"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTagsUpdated
    target = ModMonitorTarget()
    mothers = (MonitorTagsUpdated, ModMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "modMonitorTagsEvent",
        "event": "mod monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor tags updated event"
    }
