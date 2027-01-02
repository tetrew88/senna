"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_timerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the TimerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = TimerCloned
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "timerLifeCycleEvent",
        "event": "timer cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer cloned event",
        "classDescription": "class contained all basic information/functinality of a timer cloned event"
    }
