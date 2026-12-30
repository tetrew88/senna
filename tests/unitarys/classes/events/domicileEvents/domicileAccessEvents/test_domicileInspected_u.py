"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileInspected
    target = DomicileTarget()
    mothers = (DomicileAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "domicileAccessEvent",
        "event": "domicile inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile inspected event",
        "classDescription": "class contained all basic information/functinality of a domicile inspected event"
    }