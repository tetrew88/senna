"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTimeToLiveUpdated
    target = SennaHostTarget()
