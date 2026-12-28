"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessError
    target = SennaProcessTarget()
