"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentStateChanged
    target = SystemComponentTarget()
