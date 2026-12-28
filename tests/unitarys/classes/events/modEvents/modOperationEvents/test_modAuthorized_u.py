"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAuthorized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAuthorized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAuthorized
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "authorize",
        "eventType": "modOperationEvent",
        "event": "mod authorized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod authorized event",
        "classDescription": "class contained all basic information/functinality of a mod authorized event"
    }
