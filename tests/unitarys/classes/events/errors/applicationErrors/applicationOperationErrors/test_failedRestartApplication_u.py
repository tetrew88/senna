"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedRestartApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRestartApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRestartApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRestartApplication
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "restart",
        "eventType": "applicationOperationError",
        "event": "failed restart application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed restart application error",
        "classDescription": "class contained all basic information/functinality of a failed restart application error"
    }
