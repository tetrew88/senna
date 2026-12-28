"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.invalidApplicationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidApplicationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidApplicationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidApplicationChecksum
    target = ApplicationTarget()
