"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentDisabled
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateEvent",
        "event": "system component disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component disabled event",
        "classDescription": "class contained all basic information/functinality of a system component disabled event"
    }
