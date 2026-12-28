"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationLockedError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateError",
        "event": "application locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of application locked error",
        "classDescription": "class contained all basic information/functinality of an application locked error"
    }
