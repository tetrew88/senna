"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationNotFound
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "search",
        "eventType": "applicationOperationError",
        "event": "application not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of application not found error",
        "classDescription": "class contained all basic information/functinality of an application not found error"
    }
