"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerDescription
    target = TimerTarget()
    mothers = (TimerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "timerMetadataError",
        "event": "failed update timer description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer description error",
        "classDescription": "class contained all basic information/functinality of a failed update timer description error"
    }
