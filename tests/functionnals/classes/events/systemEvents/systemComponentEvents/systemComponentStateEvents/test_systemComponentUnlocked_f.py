"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentUnlocked
    target = SystemComponentTarget()
