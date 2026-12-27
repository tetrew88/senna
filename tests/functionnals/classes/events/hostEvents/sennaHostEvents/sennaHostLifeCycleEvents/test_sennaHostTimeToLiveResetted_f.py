"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTimeToLiveResetted
    target = SennaHostTarget()
