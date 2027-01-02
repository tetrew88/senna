"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerDescriptionUpdated
    target = TimerTarget()
