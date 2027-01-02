"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_timerIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the TimerIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = TimerIdentityUpdated
    target = TimerTarget()
