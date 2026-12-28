"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessProtected
    target = SennaProcessTarget()
