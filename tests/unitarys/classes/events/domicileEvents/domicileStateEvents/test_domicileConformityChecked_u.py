"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileConformityChecked
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateEvent",
        "event": "domicile conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile conformity checked event",
        "classDescription": "class contained all basic information/functinality of a domicile conformity checked event"
    }