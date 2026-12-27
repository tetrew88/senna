"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostRegistered
    target = SennaHostTarget()
