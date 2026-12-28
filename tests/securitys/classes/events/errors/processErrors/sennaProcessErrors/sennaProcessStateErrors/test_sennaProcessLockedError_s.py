"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessLockedError
    target = SennaProcessTarget()
