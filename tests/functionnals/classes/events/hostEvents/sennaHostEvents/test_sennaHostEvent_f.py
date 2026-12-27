"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostEvent
    target = SennaHostTarget()
