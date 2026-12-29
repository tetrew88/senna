"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorUnlocked
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorUnlocked, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of an application monitor unlocked event"
    }
