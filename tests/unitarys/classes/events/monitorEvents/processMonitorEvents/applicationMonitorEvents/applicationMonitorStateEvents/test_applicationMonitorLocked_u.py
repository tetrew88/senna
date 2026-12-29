"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorLocked
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorLocked, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor locked event",
        "classDescription": "class contained all basic information/functinality of an application monitor locked event"
    }
