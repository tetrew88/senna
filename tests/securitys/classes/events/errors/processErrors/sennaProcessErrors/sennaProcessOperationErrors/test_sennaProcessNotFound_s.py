"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessNotFound
    target = SennaProcessTarget()
