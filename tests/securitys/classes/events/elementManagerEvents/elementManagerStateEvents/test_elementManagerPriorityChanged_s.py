"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerPriorityChanged
    target = ElementManagerTarget()