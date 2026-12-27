"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostCloned
    target = SennaHostTarget()
