"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTagsUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorTagsUpdated, SystemMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "systemMonitorTagsEvent",
        "event": "system monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor tags updated event"
    }
