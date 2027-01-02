"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerMetadataEvent
    target = TimerTarget()
