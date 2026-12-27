"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostUpdated
    target = SennaHostTarget()
