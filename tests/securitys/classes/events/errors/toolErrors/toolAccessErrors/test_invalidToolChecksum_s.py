"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.invalidToolChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidToolChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidToolChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidToolChecksum
    target = ToolTarget()
