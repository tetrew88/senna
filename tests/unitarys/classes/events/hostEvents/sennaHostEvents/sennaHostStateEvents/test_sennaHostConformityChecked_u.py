"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostConformityChecked
    target = SennaHostTarget()
    mothers = (HostConformityChecked, SennaHostStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateEvent",
        "event": "senna host conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host conformity checked event",
        "classDescription": "class contained all basic information/functinality of a senna host conformity checked event"
    }
