"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStorageEvents.applicationMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorRegistered
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorRegistered, ApplicationMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "applicationMonitorStorageEvent",
        "event": "application monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor registered event",
        "classDescription": "class contained all basic information/functinality of an application monitor registered event"
    }
