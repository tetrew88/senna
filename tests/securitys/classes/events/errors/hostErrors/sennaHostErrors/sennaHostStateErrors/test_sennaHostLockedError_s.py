"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLockedError
    target = SennaHostTarget()
