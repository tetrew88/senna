"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentInitialized
    target = SystemComponentTarget()
