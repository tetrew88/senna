"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostModificationDenied
    target = SennaHostTarget()
