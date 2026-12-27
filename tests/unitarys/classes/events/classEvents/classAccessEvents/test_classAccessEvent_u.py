"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassAccessEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "classAccessEvent",
        "event": "class access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class access event",
        "classDescription": "class contained all basic information/functinality of a class access event"
    }
