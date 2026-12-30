"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTagsUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTagsUpdated, ProgrammedTaskMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "programmedTaskMonitorTagsEvent",
        "event": "programmed task monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor tags updated event"
    }
