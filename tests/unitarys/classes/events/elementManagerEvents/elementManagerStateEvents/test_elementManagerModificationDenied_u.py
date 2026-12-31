"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerModificationDenied
    target = ElementManagerTarget()
    mothers = (ElementManagerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "elementManagerStateEvent",
        "event": "element manager modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of element manager modification denied event",
        "classDescription": "class contained all basic information/functinality of an element manager modification denied event"
    }