"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerInitialized
    target = ElementManagerTarget()