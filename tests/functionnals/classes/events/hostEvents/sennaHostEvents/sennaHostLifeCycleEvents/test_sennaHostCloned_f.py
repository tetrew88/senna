"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostCloned
    target = SennaHostTarget()
