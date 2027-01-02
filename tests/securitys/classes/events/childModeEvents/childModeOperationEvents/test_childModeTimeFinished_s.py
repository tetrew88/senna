"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeFinished import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTimeFinished_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTimeFinished

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTimeFinished
    target = ChildModeTarget()
