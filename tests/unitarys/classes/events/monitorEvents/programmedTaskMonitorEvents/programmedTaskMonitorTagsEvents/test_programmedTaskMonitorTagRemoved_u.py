"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTagRemoved
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTagRemoved, ProgrammedTaskMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "programmedTaskMonitorTagsEvent",
        "event": "programmed task monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor tag removed event"
    }
