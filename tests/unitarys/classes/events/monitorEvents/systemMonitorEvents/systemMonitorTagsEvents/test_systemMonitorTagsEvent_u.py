"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTagsEvent
    target = SystemMonitorTarget()
    mothers = (MonitorTagsEvent, SystemMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemMonitorTagsEvent",
        "event": "system monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor tags event",
        "classDescription": "class contained all basic information/functinality of a system monitor tags event"
    }
