"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostReadOnlyError
    target = SennaHostTarget()
