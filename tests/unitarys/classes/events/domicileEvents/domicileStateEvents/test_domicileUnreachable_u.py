"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileUnreachable
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileStatus",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of domicile unreachable event",
        "classDescription": "class contained all basic information/functinality of a domicile unreachable event"
    }