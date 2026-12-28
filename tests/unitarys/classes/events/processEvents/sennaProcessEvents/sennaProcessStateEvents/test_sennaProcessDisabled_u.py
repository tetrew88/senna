"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessDisabled
    target = SennaProcessTarget()
    mothers = (ProcessDisabled, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process disabled event",
        "classDescription": "class contained all basic information/functinality of a senna process disabled event"
    }
