"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLoaded
    target = SennaHostTarget()
