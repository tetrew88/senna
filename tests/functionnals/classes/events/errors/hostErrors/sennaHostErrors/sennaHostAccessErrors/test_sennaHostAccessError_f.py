"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostAccessError
    target = SennaHostTarget()
