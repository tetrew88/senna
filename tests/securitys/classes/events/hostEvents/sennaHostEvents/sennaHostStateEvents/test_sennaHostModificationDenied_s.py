"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostModificationDenied
    target = SennaHostTarget()
