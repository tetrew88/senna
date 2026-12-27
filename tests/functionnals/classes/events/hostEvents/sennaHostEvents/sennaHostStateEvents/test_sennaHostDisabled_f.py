"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostDisabled
    target = SennaHostTarget()
