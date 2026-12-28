"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStateError
    target = SennaProcessTarget()
