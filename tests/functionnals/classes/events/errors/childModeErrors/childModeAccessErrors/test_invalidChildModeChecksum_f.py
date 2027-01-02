"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.invalidChildModeChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidChildModeChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidChildModeChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidChildModeChecksum
    target = ChildModeTarget()
