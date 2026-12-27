"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_classInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassInspected
    target = MainClassTarget()
    mothers = (ClassAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "classAccessEvent",
        "event": "class inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class inspected event",
        "classDescription": "class contained all basic information/functinality of a class inspected event"
    }
