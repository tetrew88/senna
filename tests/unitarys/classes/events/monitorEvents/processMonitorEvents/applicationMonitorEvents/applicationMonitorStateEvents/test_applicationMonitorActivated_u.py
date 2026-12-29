"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorActivated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorActivated, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor activated event",
        "classDescription": "class contained all basic information/functinality of an application monitor activated event"
    }
