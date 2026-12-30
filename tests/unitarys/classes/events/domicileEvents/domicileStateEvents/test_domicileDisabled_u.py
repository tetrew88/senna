"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileDisabled
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateEvent",
        "event": "domicile disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile disabled event",
        "classDescription": "class contained all basic information/functinality of a domicile disabled event"
    }