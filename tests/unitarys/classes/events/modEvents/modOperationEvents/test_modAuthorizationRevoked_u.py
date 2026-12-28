"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAuthorizationRevoked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAuthorizationRevoked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAuthorizationRevoked
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "revokeAuthorization",
        "eventType": "modOperationEvent",
        "event": "mod authorization revoked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod authorization revoked event",
        "classDescription": "class contained all basic information/functinality of a mod authorization revoked event"
    }
