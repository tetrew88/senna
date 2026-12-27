"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostInspected
    target = SennaHostTarget()
