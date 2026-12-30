"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorModificationDenied
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorModificationDenied, ProgrammedTaskMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of programmed task monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor modification denied event"
    }
