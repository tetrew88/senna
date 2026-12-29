"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorLoaded
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorLoaded, ApplicationMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "applicationMonitorStorageEvent",
        "event": "application monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor loaded event",
        "classDescription": "class contained all basic information/functinality of an application monitor loaded event"
    }
