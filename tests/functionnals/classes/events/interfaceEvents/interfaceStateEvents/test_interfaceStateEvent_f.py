"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceStateEvent
    target = InterfaceTarget()
