"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedLoadTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadTimer
    target = TimerTarget()
    mothers = (TimerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "timerStorageError",
        "event": "failed load timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load timer error",
        "classDescription": "class contained all basic information/functinality of a failed load timer error"
    }
