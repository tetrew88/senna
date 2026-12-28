"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.invalidSennaProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSennaProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSennaProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSennaProcessChecksum
    target = SennaProcessTarget()
