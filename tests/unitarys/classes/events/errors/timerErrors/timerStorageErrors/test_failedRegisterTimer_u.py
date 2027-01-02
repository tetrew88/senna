"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.failedRegisterTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterTimer
    target = TimerTarget()
    mothers = (TimerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "timerStorageError",
        "event": "failed register timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register timer error",
        "classDescription": "class contained all basic information/functinality of a failed register timer error"
    }
