"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationOperationErrors.failedAuthorizeApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAuthorizeApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAuthorizeApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAuthorizeApplication
    target = ApplicationTarget()
    mothers = (ApplicationOperationError,)
    defaultValues = {
        "applicationAction": "authorize",
        "eventType": "applicationOperationError",
        "event": "failed authorize application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed authorize application error",
        "classDescription": "class contained all basic information/functinality of a failed authorize application error"
    }
