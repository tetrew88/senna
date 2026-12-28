"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStartApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartApplication
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "start",
        "eventType": "applicationOperationError",
        "event": "failed start application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start application error",
        "classDescription": "class contained all basic information/functinality of a failed start application error"
    }
