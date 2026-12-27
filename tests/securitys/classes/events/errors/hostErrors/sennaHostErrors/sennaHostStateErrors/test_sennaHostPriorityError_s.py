"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostPriorityError
    target = SennaHostTarget()
