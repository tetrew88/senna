"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProgrammedTaskMonitorCloned
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorCloned, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor cloned event"
    }
