"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostError
    target = SennaHostTarget()
