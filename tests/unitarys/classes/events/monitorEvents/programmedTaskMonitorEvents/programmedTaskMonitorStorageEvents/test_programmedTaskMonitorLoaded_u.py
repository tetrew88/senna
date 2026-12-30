"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorLoaded
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorLoaded, ProgrammedTaskMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskMonitorStorageEvent",
        "event": "programmed task monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor loaded event"
    }
