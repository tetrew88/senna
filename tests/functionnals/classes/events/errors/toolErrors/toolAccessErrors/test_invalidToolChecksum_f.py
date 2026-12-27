"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.invalidToolChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidToolChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidToolChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidToolChecksum
    target = ToolTarget()
