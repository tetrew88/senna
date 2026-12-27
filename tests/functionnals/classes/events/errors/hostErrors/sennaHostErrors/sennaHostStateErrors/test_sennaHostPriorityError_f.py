"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostPriorityError
    target = SennaHostTarget()
