"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostAccessEvent
    target = SennaHostTarget()
