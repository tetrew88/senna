"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeDisabled
    target = ChildModeTarget()
