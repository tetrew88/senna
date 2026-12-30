"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorUnregistered
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorUnregistered, ProgrammedTaskMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskMonitorStorageEvent",
        "event": "programmed task monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor unregistered event"
    }
