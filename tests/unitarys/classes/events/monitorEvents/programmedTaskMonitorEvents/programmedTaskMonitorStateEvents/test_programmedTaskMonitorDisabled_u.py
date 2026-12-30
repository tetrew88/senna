"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorDisabled
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorDisabled, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor disabled event"
    }
