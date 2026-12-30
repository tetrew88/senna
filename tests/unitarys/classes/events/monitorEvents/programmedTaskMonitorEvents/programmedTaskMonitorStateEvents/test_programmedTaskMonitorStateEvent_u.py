"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStateEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStateEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor state event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor state event"
    }
