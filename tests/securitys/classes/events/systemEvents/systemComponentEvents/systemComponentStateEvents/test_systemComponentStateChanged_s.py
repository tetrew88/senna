"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentStateChanged
    target = SystemComponentTarget()
