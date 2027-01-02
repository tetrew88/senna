"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerExtraDataUpdated
    target = TimerTarget()
