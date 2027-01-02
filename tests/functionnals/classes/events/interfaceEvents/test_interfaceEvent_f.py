"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceEvent
    target = InterfaceTarget()
