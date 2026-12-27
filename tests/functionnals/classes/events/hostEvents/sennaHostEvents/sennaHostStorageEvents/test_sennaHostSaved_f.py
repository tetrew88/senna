"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSaved
    target = SennaHostTarget()
