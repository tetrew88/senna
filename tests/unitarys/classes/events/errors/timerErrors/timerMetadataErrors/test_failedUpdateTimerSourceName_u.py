"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerMetadataErrors.failedUpdateTimerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerSourceName
    target = TimerTarget()
    mothers = (TimerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "timerMetadataError",
        "event": "failed update timer source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer source name error",
        "classDescription": "class contained all basic information/functinality of a failed update timer source name error"
    }
