"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostDiscovered
    target = SennaHostTarget()
