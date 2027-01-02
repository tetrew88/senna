"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeGiven import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTimeGiven_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTimeGiven

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTimeGiven
    target = ChildModeTarget()
