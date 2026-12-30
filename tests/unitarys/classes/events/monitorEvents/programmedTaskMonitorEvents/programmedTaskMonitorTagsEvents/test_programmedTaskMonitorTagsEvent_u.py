"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTagsEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTagsEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskMonitorTagsEvent",
        "event": "programmed task monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor tags event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor tags event"
    }
