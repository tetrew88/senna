"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.invalidSystemComponentChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSystemComponentChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSystemComponentChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSystemComponentChecksum
    target = SystemComponentTarget()
