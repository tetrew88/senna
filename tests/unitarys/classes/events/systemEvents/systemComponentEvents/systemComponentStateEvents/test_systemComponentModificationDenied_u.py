"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentModificationDenied
    target = SystemComponentTarget()
    mothers = (SystemComponentStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "systemComponentStateEvent",
        "event": "system component modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of system component modification denied event",
        "classDescription": "class contained all basic information/functinality of a system component modification denied event"
    }
