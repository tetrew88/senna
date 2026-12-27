"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostSlow import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostSlow_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostSlow

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostSlow
    target = SennaHostTarget()
