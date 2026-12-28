"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessAccessError
    target = SennaProcessTarget()
