"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTagRemoved
    target = SystemMonitorTarget()
    mothers = (MonitorTagRemoved, SystemMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "systemMonitorTagsEvent",
        "event": "system monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a system monitor tag removed event"
    }
