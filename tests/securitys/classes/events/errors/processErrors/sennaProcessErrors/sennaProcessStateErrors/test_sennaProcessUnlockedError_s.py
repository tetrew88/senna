"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessUnlockedError
    target = SennaProcessTarget()
