"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerStateChanged
    target = ElementManagerTarget()