"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostRegistered
    target = SennaHostTarget()
