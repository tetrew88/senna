"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentInitialized
    target = SystemComponentTarget()
