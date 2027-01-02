"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerSourceNameUpdated
    target = TimerTarget()
