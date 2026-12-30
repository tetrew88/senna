"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorSaved
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorSaved, ProgrammedTaskMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskMonitorStorageEvent",
        "event": "programmed task monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor saved event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor saved event"
    }
