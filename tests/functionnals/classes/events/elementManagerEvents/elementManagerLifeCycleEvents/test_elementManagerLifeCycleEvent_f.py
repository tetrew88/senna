"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerLifeCycleEvent
    target = ElementManagerTarget()