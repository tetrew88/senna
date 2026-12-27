"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentLifeCycleEvent
    target = SystemComponentTarget()
