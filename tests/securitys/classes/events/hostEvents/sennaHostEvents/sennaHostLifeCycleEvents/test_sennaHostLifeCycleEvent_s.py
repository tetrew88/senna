"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLifeCycleEvent
    target = SennaHostTarget()
