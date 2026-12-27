"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostReadOnlyError
    target = SennaHostTarget()
