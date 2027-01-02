"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.timerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerMetadataError
    target = TimerTarget()
    mothers = (ClassMetadataError, TimerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "timerMetadataError",
        "event": "timer metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer metadata error",
        "classDescription": "class contained all basic information/functinality of all timer metadata error of the core"
    }
