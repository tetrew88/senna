"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorUnregistered
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorUnregistered, ApplicationMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "applicationMonitorStorageEvent",
        "event": "application monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of an application monitor unregistered event"
    }
