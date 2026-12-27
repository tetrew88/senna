"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAccessEvent
    target = SystemComponentTarget()
