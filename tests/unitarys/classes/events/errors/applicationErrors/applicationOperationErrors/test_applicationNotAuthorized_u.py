"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationNotAuthorized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationNotAuthorized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationNotAuthorized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationNotAuthorized
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "start",
        "eventType": "applicationOperationError",
        "event": "application not authorized",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of application not authorized error",
        "classDescription": "class contained all basic information/functinality of an application not authorized error"
    }
