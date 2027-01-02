"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedSaveTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveTimer
    target = TimerTarget()
    mothers = (TimerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "timerStorageError",
        "event": "failed save timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save timer error",
        "classDescription": "class contained all basic information/functinality of a failed save timer error"
    }
