"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostSlow import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSlow_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSlow

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSlow
    target = SennaHostTarget()
