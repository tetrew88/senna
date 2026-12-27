"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTagRemoved
    target = SystemTarget()
