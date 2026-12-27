"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorTagsUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorTagsUpdated, ProcessMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "processMonitorTagsEvent",
        "event": "process monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor tags updated event"
    }
