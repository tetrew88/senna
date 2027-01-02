"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeUpdated
    target = ChildModeTarget()
