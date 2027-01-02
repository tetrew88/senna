"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeUpdated
    target = ChildModeTarget()
