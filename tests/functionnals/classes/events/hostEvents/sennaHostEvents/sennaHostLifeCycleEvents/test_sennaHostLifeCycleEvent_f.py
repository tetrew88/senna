"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLifeCycleEvent
    target = SennaHostTarget()
