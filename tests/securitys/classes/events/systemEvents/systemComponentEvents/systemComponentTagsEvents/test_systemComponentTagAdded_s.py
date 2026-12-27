"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTagAdded
    target = SystemComponentTarget()
