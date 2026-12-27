"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostInactiveError
    target = SennaHostTarget()
