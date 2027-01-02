"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_timerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the TimerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = TimerIdentityUpdated
    target = TimerTarget()
