"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessInactiveError
    target = SennaProcessTarget()
