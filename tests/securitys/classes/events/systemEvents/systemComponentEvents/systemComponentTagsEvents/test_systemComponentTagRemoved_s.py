"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTagRemoved
    target = SystemComponentTarget()
