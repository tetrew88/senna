"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTagAdded
    target = SystemTarget()
