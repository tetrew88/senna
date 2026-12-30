"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileSlow import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSlow_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSlow

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSlow
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile slow",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of domicile slow event",
        "classDescription": "class contained all basic information/functinality of a domicile slow event"
    }