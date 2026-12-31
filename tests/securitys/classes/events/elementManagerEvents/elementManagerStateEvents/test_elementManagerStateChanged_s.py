"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerStateChanged
    target = ElementManagerTarget()