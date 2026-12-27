"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemAccessEvent
    target = SystemTarget()
