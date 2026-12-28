"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessConformityChecked
    target = SennaProcessTarget()
    mothers = (ProcessConformityChecked, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process conformity checked event",
        "classDescription": "class contained all basic information/functinality of a senna process conformity checked event"
    }
