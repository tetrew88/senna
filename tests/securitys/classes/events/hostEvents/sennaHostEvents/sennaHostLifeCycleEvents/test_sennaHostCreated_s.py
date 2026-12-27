"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostCreated
    target = SennaHostTarget()
