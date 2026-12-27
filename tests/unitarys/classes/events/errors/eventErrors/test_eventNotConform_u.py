"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventNotConform
    target = EventTarget()
    mothers = (ClassNotConform, EventError)
    defaultValues = {
        "eventType": "eventError",
        "event": "event not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of event not conform error",
        "classDescription": "class contained all basic information/functinality of an event not conform error"
    }
