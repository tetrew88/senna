"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerSourceNameUpdated
    target = TimerTarget()
