"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileEvent
    target = DomicileTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "domicileEvent",
        "event": "domicile event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile event",
        "classDescription": "class contained all basic information/functinality of all domicile event of the core"
    }