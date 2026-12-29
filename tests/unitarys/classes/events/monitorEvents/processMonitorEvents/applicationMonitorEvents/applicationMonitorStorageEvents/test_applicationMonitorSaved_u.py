"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorSaved
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorSaved, ApplicationMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "applicationMonitorStorageEvent",
        "event": "application monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor saved event",
        "classDescription": "class contained all basic information/functinality of an application monitor saved event"
    }
