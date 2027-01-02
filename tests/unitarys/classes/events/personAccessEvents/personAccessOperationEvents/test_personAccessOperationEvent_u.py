"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessOperationEvent
    target = PersonAccessTarget()
    mothers = (PersonAccessEvent,)
    defaultValues = {
        "personAccessAction": "",
        "eventType": "personAccessOperationEvent",
        "event": "person access operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access operation event",
        "classDescription": "class contained all basic information/functinality of all person access operation event of the core"
    }
