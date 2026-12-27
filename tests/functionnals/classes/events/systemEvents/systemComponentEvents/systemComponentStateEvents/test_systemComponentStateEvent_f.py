"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentStateEvent
    target = SystemComponentTarget()
