"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessActivated
    target = SennaProcessTarget()
    mothers = (ProcessActivated, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process activated event",
        "classDescription": "class contained all basic information/functinality of a senna process activated event"
    }
