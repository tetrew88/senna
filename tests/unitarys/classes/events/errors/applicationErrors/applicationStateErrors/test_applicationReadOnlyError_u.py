"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.applicationReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationReadOnlyError
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "applicationStateError",
        "event": "application read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application read only error",
        "classDescription": "class contained all basic information/functinality of an application read only error"
    }
