"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerIdentity
    target = TimerTarget()
    mothers = (TimerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "timerMetadataError",
        "event": "failed update timer identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer identity error",
        "classDescription": "class contained all basic information/functinality of a failed update timer identity error"
    }
