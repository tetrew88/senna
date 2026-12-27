"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostActivated
    target = SennaHostTarget()
