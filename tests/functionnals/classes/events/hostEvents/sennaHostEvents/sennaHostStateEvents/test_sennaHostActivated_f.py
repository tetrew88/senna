"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostActivated
    target = SennaHostTarget()
