"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeCreated
    target = ChildModeTarget()
