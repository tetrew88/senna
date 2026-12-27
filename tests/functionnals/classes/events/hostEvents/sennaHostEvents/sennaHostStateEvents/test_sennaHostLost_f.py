"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLost
    target = SennaHostTarget()
