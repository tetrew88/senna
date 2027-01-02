"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerExtraDataUpdated
    target = TimerTarget()
