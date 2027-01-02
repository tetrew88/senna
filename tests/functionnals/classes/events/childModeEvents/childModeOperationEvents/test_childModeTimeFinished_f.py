"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeFinished import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTimeFinished_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTimeFinished

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTimeFinished
    target = ChildModeTarget()
