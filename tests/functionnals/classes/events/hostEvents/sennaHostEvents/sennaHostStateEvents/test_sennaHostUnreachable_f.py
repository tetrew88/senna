"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostUnreachable
    target = SennaHostTarget()
