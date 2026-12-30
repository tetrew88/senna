"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStateEvent
    target = DomicileTarget()
    mothers = (ClassStateEvent, DomicileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile state event",
        "classDescription": "class contained all basic information/functinality of a domicile state event"
    }