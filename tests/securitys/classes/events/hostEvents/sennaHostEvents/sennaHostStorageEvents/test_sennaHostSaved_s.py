"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostSaved
    target = SennaHostTarget()
