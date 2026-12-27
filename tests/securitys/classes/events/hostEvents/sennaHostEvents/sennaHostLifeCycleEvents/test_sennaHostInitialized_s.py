"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostInitialized
    target = SennaHostTarget()
