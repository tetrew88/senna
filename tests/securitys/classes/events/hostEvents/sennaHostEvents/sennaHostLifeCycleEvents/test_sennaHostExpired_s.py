"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostExpired
    target = SennaHostTarget()
