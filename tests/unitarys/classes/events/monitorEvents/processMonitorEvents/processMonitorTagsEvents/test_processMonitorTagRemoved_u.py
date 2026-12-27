"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTagRemoved
    target = ProcessMonitorTarget()
    mothers = (MonitorTagRemoved, ProcessMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "processMonitorTagsEvent",
        "event": "process monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a process monitor tag removed event"
    }
