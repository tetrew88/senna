"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeModificationDenied
    target = ChildModeTarget()
