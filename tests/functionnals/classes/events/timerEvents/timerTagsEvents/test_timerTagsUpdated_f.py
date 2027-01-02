"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerTagsUpdated
    target = TimerTarget()
