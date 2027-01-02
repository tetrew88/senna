"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStorageErrors.timerStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStorageError
    target = TimerTarget()
    mothers = (ClassStorageError, TimerError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "timerStorageError",
        "event": "timer storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer storage error",
        "classDescription": "class contained all basic information/functinality of all timer storage error of the core"
    }
