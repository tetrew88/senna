"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorModificationDenied
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorModificationDenied, ApplicationMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of application monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of an application monitor modification denied event"
    }
