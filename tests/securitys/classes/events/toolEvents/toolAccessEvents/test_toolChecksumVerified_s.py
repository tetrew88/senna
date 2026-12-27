"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolChecksumVerified
    target = ToolTarget()
