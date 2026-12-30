"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorUpdated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorUpdated, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor updated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor updated event"
    }
