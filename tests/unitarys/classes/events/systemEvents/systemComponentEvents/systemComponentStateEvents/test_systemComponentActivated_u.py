"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentActivated
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateEvent",
        "event": "system component activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component activated event",
        "classDescription": "class contained all basic information/functinality of a system component activated event"
    }
