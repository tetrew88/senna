"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessOperationError
    target = SennaProcessTarget()
