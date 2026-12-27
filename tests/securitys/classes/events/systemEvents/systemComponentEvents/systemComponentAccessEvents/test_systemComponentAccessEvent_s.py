"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAccessEvent
    target = SystemComponentTarget()
