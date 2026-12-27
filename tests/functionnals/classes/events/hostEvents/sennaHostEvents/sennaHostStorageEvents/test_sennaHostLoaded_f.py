"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLoaded
    target = SennaHostTarget()
