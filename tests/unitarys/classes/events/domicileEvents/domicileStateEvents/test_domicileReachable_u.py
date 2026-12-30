"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileReachable
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileStatus",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile reachable event",
        "classDescription": "class contained all basic information/functinality of a domicile reachable event"
    }