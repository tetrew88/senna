"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationActiveError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateError",
        "event": "application active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of application active error",
        "classDescription": "class contained all basic information/functinality of an application active error"
    }
