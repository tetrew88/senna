"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationDisabled
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateEvent",
        "event": "application disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application disabled event",
        "classDescription": "class contained all basic information/functinality of an application disabled event"
    }
