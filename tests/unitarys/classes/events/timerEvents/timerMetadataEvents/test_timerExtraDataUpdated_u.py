"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerExtraDataUpdated
    target = TimerTarget()
    mothers = (TimerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "timerMetadataEvent",
        "event": "timer extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer extra data updated event",
        "classDescription": "class contained all basic information/functinality of a timer extra data updated event"
    }
