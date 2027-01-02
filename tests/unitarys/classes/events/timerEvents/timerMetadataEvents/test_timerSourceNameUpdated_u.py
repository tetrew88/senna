"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerSourceNameUpdated
    target = TimerTarget()
    mothers = (TimerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "timerMetadataEvent",
        "event": "timer source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer source name updated event",
        "classDescription": "class contained all basic information/functinality of a timer source name updated event"
    }
