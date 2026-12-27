"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostReachable
    target = SennaHostTarget()
