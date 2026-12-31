"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerExpired
    target = ElementManagerTarget()