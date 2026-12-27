"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolChecksumVerified
    target = ToolTarget()
