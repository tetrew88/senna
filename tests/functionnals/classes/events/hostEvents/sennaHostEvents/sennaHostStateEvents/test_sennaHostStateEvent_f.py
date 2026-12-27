"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostStateEvent
    target = SennaHostTarget()
