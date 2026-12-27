"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostStorageEvent
    target = SennaHostTarget()
