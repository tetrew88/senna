"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTagsEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorTagsEvent, ProcessMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processMonitorTagsEvent",
        "event": "process monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor tags event",
        "classDescription": "class contained all basic information/functinality of a process monitor tags event"
    }
