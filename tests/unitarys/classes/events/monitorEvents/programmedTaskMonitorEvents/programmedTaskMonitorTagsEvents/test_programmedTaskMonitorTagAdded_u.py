"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTagAdded
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTagAdded, ProgrammedTaskMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "programmedTaskMonitorTagsEvent",
        "event": "programmed task monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor tag added event"
    }
