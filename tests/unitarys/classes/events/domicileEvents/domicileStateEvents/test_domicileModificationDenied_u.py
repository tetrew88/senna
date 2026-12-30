"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileModificationDenied
    target = DomicileTarget()
    mothers = (DomicileStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "domicileStateEvent",
        "event": "domicile modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of domicile modification denied event",
        "classDescription": "class contained all basic information/functinality of a domicile modification denied event"
    }