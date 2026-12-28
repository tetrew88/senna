"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.applicationOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationOperationError
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent, ApplicationError)
    defaultValues = {
        "applicationAction": "",
        "eventType": "applicationOperationError",
        "event": "application operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application operation error",
        "classDescription": "class contained all basic information/functinality of all application operation error of the core"
    }
