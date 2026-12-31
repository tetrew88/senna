"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerPriorityChanged
    target = ElementManagerTarget()