"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostUnreachable
    target = SennaHostTarget()
