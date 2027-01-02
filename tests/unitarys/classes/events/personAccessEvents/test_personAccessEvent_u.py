"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessEvent
    target = PersonAccessTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "personAccessEvent",
        "event": "person access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access event",
        "classDescription": "class contained all basic information/functinality of all person access event of the core"
    }
