"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeModificationDenied
    target = ChildModeTarget()
