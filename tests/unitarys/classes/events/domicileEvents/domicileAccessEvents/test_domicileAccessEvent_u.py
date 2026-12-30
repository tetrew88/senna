"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileAccessEvent
    target = DomicileTarget()
    mothers = (ClassAccessEvent, DomicileEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileAccessEvent",
        "event": "domicile access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile access event",
        "classDescription": "class contained all basic information/functinality of a domicile access event"
    }