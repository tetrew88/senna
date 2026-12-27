"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostUpdated
    target = SennaHostTarget()
