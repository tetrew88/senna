"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTimeToLiveResetted
    target = SennaHostTarget()
