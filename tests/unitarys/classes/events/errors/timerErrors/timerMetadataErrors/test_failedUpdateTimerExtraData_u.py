"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerExtraData
    target = TimerTarget()
    mothers = (TimerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "timerMetadataError",
        "event": "failed update timer extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update timer extra data error"
    }
