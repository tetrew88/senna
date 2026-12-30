"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorActivated
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorActivated, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor activated event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor activated event"
    }
