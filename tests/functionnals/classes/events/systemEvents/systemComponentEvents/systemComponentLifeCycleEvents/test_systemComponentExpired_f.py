"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentExpired
    target = SystemComponentTarget()
