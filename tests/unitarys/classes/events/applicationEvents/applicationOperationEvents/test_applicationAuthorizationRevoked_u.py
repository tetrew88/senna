"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationOperationEvents.applicationAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationAuthorizationRevoked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationAuthorizationRevoked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationAuthorizationRevoked
    target = ApplicationTarget()
    mothers = (ApplicationOperationEvent,)
    defaultValues = {
        "applicationAction": "revokeAuthorization",
        "eventType": "applicationOperationEvent",
        "event": "application authorization revoked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application authorization revoked event",
        "classDescription": "class contained all basic information/functinality of an application authorization revoked event"
    }
