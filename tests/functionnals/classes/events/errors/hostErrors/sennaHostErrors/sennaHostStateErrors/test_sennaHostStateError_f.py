"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostStateError
    target = SennaHostTarget()
