"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.invalidSystemComponentChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSystemComponentChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSystemComponentChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSystemComponentChecksum
    target = SystemComponentTarget()
