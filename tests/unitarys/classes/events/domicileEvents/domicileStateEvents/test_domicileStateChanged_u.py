"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStateChanged
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile state changed event",
        "classDescription": "class contained all basic information/functinality of a domicile state changed event"
    }