"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileDiscovered
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileStatus",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile discovered event",
        "classDescription": "class contained all basic information/functinality of a domicile discovered event"
    }