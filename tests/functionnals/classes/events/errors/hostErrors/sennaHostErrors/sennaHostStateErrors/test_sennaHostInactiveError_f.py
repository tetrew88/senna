"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostInactiveError
    target = SennaHostTarget()
