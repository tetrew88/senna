"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostStateChanged
    target = SennaHostTarget()
