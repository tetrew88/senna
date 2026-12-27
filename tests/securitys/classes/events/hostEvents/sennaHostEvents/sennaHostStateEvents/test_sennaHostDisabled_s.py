"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostDisabled
    target = SennaHostTarget()
