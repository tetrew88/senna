"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.invalidProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProcessChecksum
    target = ProcessTarget()
