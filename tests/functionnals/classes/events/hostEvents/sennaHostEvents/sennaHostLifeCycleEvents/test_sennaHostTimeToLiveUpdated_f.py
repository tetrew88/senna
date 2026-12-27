"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTimeToLiveUpdated
    target = SennaHostTarget()
