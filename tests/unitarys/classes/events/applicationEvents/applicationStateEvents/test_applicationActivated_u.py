"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationActivated
    target = ApplicationTarget()
    mothers = (ApplicationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateEvent",
        "event": "application activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application activated event",
        "classDescription": "class contained all basic information/functinality of an application activated event"
    }
