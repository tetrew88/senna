"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerIdentityUpdated
    target = TimerTarget()
    mothers = (TimerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "timerMetadataEvent",
        "event": "timer identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer identity updated event",
        "classDescription": "class contained all basic information/functinality of a timer identity updated event"
    }
