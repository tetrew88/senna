"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerMetadataEvent
    target = TimerTarget()
