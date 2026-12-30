"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLocked
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateEvent",
        "event": "domicile locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile locked event",
        "classDescription": "class contained all basic information/functinality of a domicile locked event"
    }