"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostResponseNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostResponseNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostResponseNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostResponseNormalized
    target = SennaHostTarget()
