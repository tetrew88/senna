"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostResponseNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostResponseNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostResponseNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostResponseNormalized
    target = SennaHostTarget()
