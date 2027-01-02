"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceAccessEvent
    target = InterfaceTarget()
