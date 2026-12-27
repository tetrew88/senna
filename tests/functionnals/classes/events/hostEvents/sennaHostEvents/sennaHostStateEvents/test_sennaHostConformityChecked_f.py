"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostConformityChecked
    target = SennaHostTarget()
