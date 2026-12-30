"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileResponseNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileResponseNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileResponseNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileResponseNormalized
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "domicileResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateEvent",
        "event": "domicile response normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile response normalized event",
        "classDescription": "class contained all basic information/functinality of a domicile response normalized event"
    }