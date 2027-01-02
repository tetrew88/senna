"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonOperationEvent
    target = PersonTarget()
    mothers = (PersonEvent,)
    defaultValues = {
        "personAction": "",
        "eventType": "personOperationEvent",
        "event": "person operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person operation event",
        "classDescription": "class contained all basic information/functinality of all person operation event of the core"
    }
