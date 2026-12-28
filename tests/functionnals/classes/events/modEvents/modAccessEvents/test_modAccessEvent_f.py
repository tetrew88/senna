"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAccessEvent
    target = ModTarget()
