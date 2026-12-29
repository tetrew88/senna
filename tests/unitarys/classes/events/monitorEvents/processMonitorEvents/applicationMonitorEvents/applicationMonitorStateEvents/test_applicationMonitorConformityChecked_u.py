"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorConformityChecked
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorConformityChecked, ApplicationMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateEvent",
        "event": "application monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of an application monitor conformity checked event"
    }
