"""extra import"""
import unittest

"""core imports"""
from classes.events.unknownEvent import *
from tests.commons.commonEventTests_u import *

class Test_unknownEvent_u(CommonEventTests_u, unittest.TestCase):
    """
        testing class of the UnknownEvent

            heritage:
                CommonEventTests_u
    """

    eventClass = UnknownEvent
    mothers = (Event,)
    defaultValues = {
        "eventType": "unknownEvent",
        "event": "unknown event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of unknown event",
        "classDescription": "class contained all basic information/functinality of an unknown event"
    }
