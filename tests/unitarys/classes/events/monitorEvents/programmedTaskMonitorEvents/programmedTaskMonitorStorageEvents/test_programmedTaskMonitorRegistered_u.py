"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorRegistered
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorRegistered, ProgrammedTaskMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskMonitorStorageEvent",
        "event": "programmed task monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor registered event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor registered event"
    }
