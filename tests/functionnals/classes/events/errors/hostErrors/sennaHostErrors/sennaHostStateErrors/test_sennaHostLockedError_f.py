"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLockedError
    target = SennaHostTarget()
