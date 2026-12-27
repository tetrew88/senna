"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentLocked
    target = SystemComponentTarget()
