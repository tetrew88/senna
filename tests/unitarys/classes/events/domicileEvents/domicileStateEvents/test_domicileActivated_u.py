"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileActivated
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateEvent",
        "event": "domicile activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile activated event",
        "classDescription": "class contained all basic information/functinality of a domicile activated event"
    }