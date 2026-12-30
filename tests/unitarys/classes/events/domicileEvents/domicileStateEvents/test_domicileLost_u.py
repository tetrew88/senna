"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLost
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileStatus",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile lost event",
        "classDescription": "class contained all basic information/functinality of a domicile lost event"
    }