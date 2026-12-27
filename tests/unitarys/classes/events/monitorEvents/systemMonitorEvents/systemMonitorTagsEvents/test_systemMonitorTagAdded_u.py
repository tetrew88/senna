"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTagAdded
    target = SystemMonitorTarget()
    mothers = (MonitorTagAdded, SystemMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "systemMonitorTagsEvent",
        "event": "system monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a system monitor tag added event"
    }
