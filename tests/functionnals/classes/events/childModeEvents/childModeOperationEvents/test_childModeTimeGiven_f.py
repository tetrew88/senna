"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeGiven import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTimeGiven_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTimeGiven

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTimeGiven
    target = ChildModeTarget()
