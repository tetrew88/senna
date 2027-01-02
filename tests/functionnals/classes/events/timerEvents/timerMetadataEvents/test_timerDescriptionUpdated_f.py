"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerDescriptionUpdated
    target = TimerTarget()
