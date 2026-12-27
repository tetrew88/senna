"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostConformityChecked
    target = SennaHostTarget()
