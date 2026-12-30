"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicilePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePriorityChanged
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "domicileStateEvent",
        "event": "domicile priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile priority changed event",
        "classDescription": "class contained all basic information/functinality of a domicile priority changed event"
    }