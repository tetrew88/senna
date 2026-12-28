"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationModificationDenied
    target = ApplicationTarget()
    mothers = (ApplicationStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "applicationStateEvent",
        "event": "application modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of application modification denied event",
        "classDescription": "class contained all basic information/functinality of an application modification denied event"
    }
