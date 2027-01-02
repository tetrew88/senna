"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedUnregisterTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterTimer
    target = TimerTarget()
    mothers = (TimerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "timerStorageError",
        "event": "failed unregister timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister timer error",
        "classDescription": "class contained all basic information/functinality of a failed unregister timer error"
    }
