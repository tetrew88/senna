"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorCreated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorCreated, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor created event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor created event"
    }
