"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceAccessEvent
    target = InterfaceTarget()
