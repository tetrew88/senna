"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStorageEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStorageEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskMonitorStorageEvent",
        "event": "programmed task monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor storage event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor storage event"
    }
