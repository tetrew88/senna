"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTagAdded
    target = ProcessMonitorTarget()
    mothers = (MonitorTagAdded, ProcessMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "processMonitorTagsEvent",
        "event": "process monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a process monitor tag added event"
    }
