"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonEvent
    target = PersonTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "personEvent",
        "event": "person event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person event",
        "classDescription": "class contained all basic information/functinality of all person event of the core"
    }
