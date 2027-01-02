"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeCreated
    target = ChildModeTarget()
