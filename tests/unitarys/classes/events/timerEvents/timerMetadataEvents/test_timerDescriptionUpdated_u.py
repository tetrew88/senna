"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerDescriptionUpdated
    target = TimerTarget()
    mothers = (TimerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "timerMetadataEvent",
        "event": "timer description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer description updated event",
        "classDescription": "class contained all basic information/functinality of a timer description updated event"
    }
