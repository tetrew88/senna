"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLocked
    target = SennaHostTarget()
