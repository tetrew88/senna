"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostStorageEvent
    target = SennaHostTarget()
