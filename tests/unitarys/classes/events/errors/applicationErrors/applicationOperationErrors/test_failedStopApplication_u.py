"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedStopApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopApplication
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "stop",
        "eventType": "applicationOperationError",
        "event": "failed stop application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop application error",
        "classDescription": "class contained all basic information/functinality of a failed stop application error"
    }
