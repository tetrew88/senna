"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostInspected
    target = SennaHostTarget()
