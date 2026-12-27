"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostExpired
    target = SennaHostTarget()
