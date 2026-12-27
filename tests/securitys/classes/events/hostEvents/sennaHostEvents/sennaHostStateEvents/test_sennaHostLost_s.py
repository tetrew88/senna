"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLost
    target = SennaHostTarget()
