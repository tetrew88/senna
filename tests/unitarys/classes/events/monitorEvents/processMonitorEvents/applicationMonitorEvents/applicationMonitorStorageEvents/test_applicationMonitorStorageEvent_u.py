"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStorageEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStorageEvent, ApplicationMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "applicationMonitorStorageEvent",
        "event": "application monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor storage event",
        "classDescription": "class contained all basic information/functinality of an application monitor storage event"
    }
