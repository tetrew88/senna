"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.invalidSennaProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSennaProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSennaProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSennaProcessChecksum
    target = SennaProcessTarget()
