"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventConformityChecked
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateEvent",
        "event": "event conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event conformity checked event",
        "classDescription": "class contained all basic information/functinality of an event conformity checked event"
    }
