"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostReachable
    target = SennaHostTarget()
