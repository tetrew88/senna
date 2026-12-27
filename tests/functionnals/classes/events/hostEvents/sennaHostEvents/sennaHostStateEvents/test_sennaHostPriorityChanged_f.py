"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostPriorityChanged
    target = SennaHostTarget()
