"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostActiveError
    target = SennaHostTarget()
