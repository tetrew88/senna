"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemAccessEvent
    target = SystemTarget()
