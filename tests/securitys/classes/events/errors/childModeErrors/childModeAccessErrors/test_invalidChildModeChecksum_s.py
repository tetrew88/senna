"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.invalidChildModeChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidChildModeChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidChildModeChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidChildModeChecksum
    target = ChildModeTarget()
