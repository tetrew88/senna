"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationPriorityChanged
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "applicationStateEvent",
        "event": "application priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application priority changed event",
        "classDescription": "class contained all basic information/functinality of an application priority changed event"
    }
