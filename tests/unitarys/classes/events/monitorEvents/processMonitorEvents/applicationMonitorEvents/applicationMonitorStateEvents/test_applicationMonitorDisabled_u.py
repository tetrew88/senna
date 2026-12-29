"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorDisabled
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorDisabled, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor disabled event",
        "classDescription": "class contained all basic information/functinality of an application monitor disabled event"
    }
