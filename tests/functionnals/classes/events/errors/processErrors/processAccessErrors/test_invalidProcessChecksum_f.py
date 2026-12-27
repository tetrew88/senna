"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.invalidProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProcessChecksum
    target = ProcessTarget()
