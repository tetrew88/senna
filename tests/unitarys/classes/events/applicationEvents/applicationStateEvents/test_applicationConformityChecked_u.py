"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationConformityChecked
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateEvent",
        "event": "application conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application conformity checked event",
        "classDescription": "class contained all basic information/functinality of an application conformity checked event"
    }
